from datetime import timedelta

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.routing import APIRoute
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.core.rbac import require_roles
from app.config import settings
from app.core.security import create_access_token
from app.db.session import get_db
from app.schemas import Token, UserCreate
from app.services import authenticate_user, create_user
from app.services.auth_service import (
    DuplicateRegistrationError,
    RegistrationError,
)

class SecureAuthenticationRoute(APIRoute):
    def get_route_handler(self):
        original_handler = super().get_route_handler()

        async def secure_handler(request: Request):
            try:
                return await original_handler(request)
            except RequestValidationError:
                return JSONResponse(
                    status_code=422,
                    content={
                        "detail": "Invalid authentication request"
                    },
                )

        return secure_handler


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
    route_class=SecureAuthenticationRoute,
)


@router.post("/register")
def register(
    user: UserCreate,
    db: Session = Depends(get_db),
):
    try:
        new_user = create_user(
            db=db,
            full_name=user.full_name,
            email=user.email,
            password=user.password.get_secret_value(),
        )
    except DuplicateRegistrationError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Registration could not be completed",
        ) from None
    except RegistrationError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration could not be completed",
        ) from None

    return {
        "id": str(new_user.id),
        "email": new_user.email,
    }


@router.post(
    "/login",
    response_model=Token,
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    user = authenticate_user(
        db=db,
        email=form_data.username,
        password=form_data.password,
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    access_token = create_access_token(
        data={"sub": user.email},
        expires_delta=timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES,
        ),
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }


@router.get("/me")
def get_me(
    current_user=Depends(get_current_user),
):
    return {
        "id": str(current_user.id),
        "full_name": current_user.full_name,
        "email": current_user.email,
        "role": current_user.role,
        "is_active": current_user.is_active,
    }

@router.get("/admin")
def admin_only(
    current_user=Depends(require_roles("admin")),
):
    return {
        "message": "Welcome Admin",
        "user": current_user.email,
    }
