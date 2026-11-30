# ============================================================
# DocPulse - Terraform (ambiente DEV)
# ============================================================

terraform {
  required_version = ">= 1.7"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }

  backend "s3" {
    # Configure o bucket/estado remoto ao provisionar de fato
    bucket         = "docpulse-tfstate-dev"
    key            = "terraform.tfstate"
    region         = "us-east-1"
    encrypt        = true
    dynamodb_table = "docpulse-tfstate-lock"
  }
}

provider "aws" {
  region = var.aws_region
}
