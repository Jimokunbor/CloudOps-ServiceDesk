import base64
import json
import subprocess
from datetime import datetime, timedelta, timezone

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID, ExtendedKeyUsageOID


CONTEXT = "kind-cloudops-dev"
NAMESPACE = "kube-system"
SECRET = "metrics-server-tls"


def kubectl(*args):
    return subprocess.check_output(
        ["kubectl", "--context", CONTEXT, *args],
        text=True
    ).strip()


def encode(value):
    return base64.b64encode(value).decode("ascii")


def main():
    if kubectl(
        "-n", NAMESPACE, "get", "secret", SECRET,
        "--ignore-not-found", "-o", "name"
    ):
        raise RuntimeError("Metrics Server TLS Secret already exists")

    if kubectl(
        "get", "apiservice", "v1beta1.metrics.k8s.io",
        "--ignore-not-found", "-o", "name"
    ):
        raise RuntimeError("Metrics APIService already exists")

    now = datetime.now(timezone.utc)

    # I generate a dedicated CA without exporting its private key.
    ca_key = ec.generate_private_key(ec.SECP256R1())
    ca_name = x509.Name([
        x509.NameAttribute(
            NameOID.COMMON_NAME, "CloudOps Metrics Server CA"
        )
    ])

    ca_cert = (
        x509.CertificateBuilder()
        .subject_name(ca_name)
        .issuer_name(ca_name)
        .public_key(ca_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - timedelta(minutes=5))
        .not_valid_after(now + timedelta(days=365))
        .add_extension(
            x509.BasicConstraints(ca=True, path_length=0),
            critical=True
        )
        .sign(ca_key, hashes.SHA256())
    )

    # I restrict the service certificate to Metrics Server DNS identities.
    service_key = ec.generate_private_key(ec.SECP256R1())
    service_name = "metrics-server.kube-system.svc"

    service_cert = (
        x509.CertificateBuilder()
        .subject_name(x509.Name([
            x509.NameAttribute(NameOID.COMMON_NAME, service_name)
        ]))
        .issuer_name(ca_name)
        .public_key(service_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - timedelta(minutes=5))
        .not_valid_after(now + timedelta(days=90))
        .add_extension(
            x509.BasicConstraints(ca=False, path_length=None),
            critical=True
        )
        .add_extension(
            x509.SubjectAlternativeName([
                x509.DNSName(service_name),
                x509.DNSName(f"{service_name}.cluster.local")
            ]),
            critical=False
        )
        .add_extension(
            x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]),
            critical=False
        )
        .sign(ca_key, hashes.SHA256())
    )

    ca_key.public_key().verify(
        service_cert.signature,
        service_cert.tbs_certificate_bytes,
        ec.ECDSA(service_cert.signature_hash_algorithm)
    )

    secret = {
        "apiVersion": "v1",
        "kind": "Secret",
        "metadata": {
            "name": SECRET,
            "namespace": NAMESPACE
        },
        "type": "kubernetes.io/tls",
        "data": {
            "tls.crt": encode(
                service_cert.public_bytes(serialization.Encoding.PEM)
            ),
            "tls.key": encode(service_key.private_bytes(
                serialization.Encoding.PEM,
                serialization.PrivateFormat.PKCS8,
                serialization.NoEncryption()
            )),
            "ca.crt": encode(
                ca_cert.public_bytes(serialization.Encoding.PEM)
            )
        }
    }

    # I provision credentials through standard input, not plaintext files.
    for extra in (["--dry-run=server"], []):
        result = subprocess.run(
            [
                "kubectl", "--context", CONTEXT,
                "create", "-f", "-", *extra
            ],
            input=json.dumps(secret),
            text=True,
            capture_output=True
        )

        if result.returncode != 0:
            raise RuntimeError("TLS Secret provisioning failed")

        print(result.stdout.strip())

    print("\n=== METRICS SERVER TLS PROVISIONING ===")
    print("Dedicated certificate authority: GENERATED")
    print("Service certificate signature: VERIFIED")
    print(f"Service DNS identity: {service_name}")
    print("Service certificate validity: 90 days")
    print("CA private key exported: No")
    print("Private key files created: None")
    print("Credentials displayed: None")
    print("METRICS SERVER TLS PROVISIONING: PASSED")


if __name__ == "__main__":
    main()
