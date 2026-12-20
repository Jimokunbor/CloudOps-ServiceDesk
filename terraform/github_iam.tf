# GitHub Actions IAM Trust Policy
# Restricts AWS authentication to the CloudOps ServiceDesk main branch
# using immutable GitHub owner and repository identifiers.

data "aws_iam_policy_document" "github_actions_trust" {
  statement {
    effect  = "Allow"
    actions = ["sts:AssumeRoleWithWebIdentity"]

    principals {
      type = "Federated"

      identifiers = [
        aws_iam_openid_connect_provider.github.arn
      ]
    }

    condition {
      test     = "StringEquals"
      variable = "token.actions.githubusercontent.com:aud"
      values   = ["sts.amazonaws.com"]
    }

    condition {
      test     = "StringEquals"
      variable = "token.actions.githubusercontent.com:sub"

      values = [
        "repo:Jimokunbor@130062738/CloudOps-ServiceDesk@1314982228:ref:refs/heads/main"
      ]
    }
  }
}

# Dedicated IAM Role for GitHub Actions

resource "aws_iam_role" "github_actions" {
  name                 = "${local.project_name}-github-actions"
  assume_role_policy   = data.aws_iam_policy_document.github_actions_trust.json
  max_session_duration = 3600

  tags = merge(local.common_tags, {
    Name    = "${local.project_name}-github-actions"
    Service = "IAM"
    Purpose = "Secure CI/CD Authentication"
  })
}

# GitHub Actions ECR Least-Privilege Policy

data "aws_iam_policy_document" "github_actions_ecr" {
  statement {
    sid     = "ECRAuthentication"
    effect  = "Allow"
    actions = ["ecr:GetAuthorizationToken"]

    resources = ["*"]
  }

  statement {
    sid    = "CloudOpsECRRepositoryAccess"
    effect = "Allow"

    actions = [
      "ecr:BatchCheckLayerAvailability",
      "ecr:BatchGetImage",
      "ecr:CompleteLayerUpload",
      "ecr:GetDownloadUrlForLayer",
      "ecr:InitiateLayerUpload",
      "ecr:PutImage",
      "ecr:UploadLayerPart",
      "ecr:DescribeImages"
    ]

    resources = [
      aws_ecr_repository.cloudops.arn
    ]
  }
}

# Dedicated ECR IAM Policy

resource "aws_iam_policy" "github_actions_ecr" {
  name        = "${local.project_name}-github-actions-ecr"
  description = "Restricted ECR access for CloudOps ServiceDesk CI/CD"
  policy      = data.aws_iam_policy_document.github_actions_ecr.json

  tags = merge(local.common_tags, {
    Name    = "${local.project_name}-github-actions-ecr"
    Service = "IAM"
    Purpose = "Least-Privilege ECR Access"
  })
}

# Attach ECR Policy to GitHub Actions IAM Role

resource "aws_iam_role_policy_attachment" "github_actions_ecr" {
  role       = aws_iam_role.github_actions.name
  policy_arn = aws_iam_policy.github_actions_ecr.arn
}