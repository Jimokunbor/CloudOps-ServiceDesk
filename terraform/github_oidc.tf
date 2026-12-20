# GitHub Actions OpenID Connect Identity Provider
# Enables secure federated authentication between GitHub Actions and AWS

resource "aws_iam_openid_connect_provider" "github" {
  url = "https://token.actions.githubusercontent.com"

  client_id_list = [
    "sts.amazonaws.com"
  ]

  tags = merge(local.common_tags, {
    Name    = "${local.project_name}-github-oidc"
    Service = "IAM"
    Purpose = "GitHub Actions Federated Authentication"
  })
}