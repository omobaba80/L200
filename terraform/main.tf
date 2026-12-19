terraform {
  required_version = ">= 1.3.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

variable "project_id" {
  type    = string
  default = "kenny-test-467319"
}

variable "region" {
  type    = string
  default = "europe-west2"
}

# Secret Manager for Secure Secret Management
resource "google_secret_manager_secret" "api_key" {
  secret_id = "agent-runtime-token"
  replication {
    auto {}
  }
}

# Cloud Run deployment for Agent service
resource "google_cloud_run_v2_service" "agent_service" {
  name     = "fsi-compliance-agent"
  location = var.region

  template {
    containers {
      image = "gcr.io/${var.project_id}/fsi-compliance-agent:latest"
      env {
        name  = "PROJECT_ID"
        value = var.project_id
      }
      env {
        name  = "REGION"
        value = var.region
      }
    }
  }
}
