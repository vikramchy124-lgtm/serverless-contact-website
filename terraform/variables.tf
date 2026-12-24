variable "aws_region" {
  description = "AWS region for the project"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Project name"
  type        = string
  default     = "serverless-contact-website"
}

variable "website_bucket_name" {
  description = "Globally unique name for the private website bucket"
  type        = string
}

variable "lambda_function_name" {
  description = "Name of the contact form Lambda function"
  type        = string
  default     = "serverless-contact-website-contact"
}

variable "sender_email" {
  description = "Verified SES sender email address"
  type        = string
  sensitive   = true
}

variable "owner_email" {
  description = "Email address receiving contact messages"
  type        = string
  sensitive   = true
}
