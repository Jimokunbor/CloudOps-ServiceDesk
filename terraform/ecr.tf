# Amazon Elastic Container Registry
# Private container image repository for CloudOps ServiceDesk

resource "aws_ecr_repository" "cloudops" {
  name                 = "cloudops-servicedesk"
  image_tag_mutability = "IMMUTABLE"
  force_delete         = false

  # Container image encryption
  encryption_configuration {
    encryption_type = "AES256"
  }

  # Basic container vulnerability scanning
  image_scanning_configuration {
    scan_on_push = true
  }

  # Enterprise resource tagging
  tags = merge(local.common_tags, {
    Name    = "${local.project_name}-ecr"
    Service = "ECR"
    Purpose = "Container Image Registry"
  })
}
# Amazon ECR Image Lifecycle Policy
# Retain the two most recently pushed container images

resource "aws_ecr_lifecycle_policy" "cloudops" {
  repository = aws_ecr_repository.cloudops.name

  policy = jsonencode({
    rules = [
      {
        rulePriority = 1
        description  = "Retain the two most recently pushed container images"

        selection = {
          tagStatus   = "any"
          countType   = "imageCountMoreThan"
          countNumber = 2
        }

        action = {
          type = "expire"
        }
      }
    ]
  })
}