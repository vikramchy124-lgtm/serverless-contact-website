variable "origin_domain_name" {
  description = "Regional domain name of the private S3 bucket"
  type        = string
}

variable "bucket_id" {
  description = "ID of the private S3 website bucket"
  type        = string
}

variable "bucket_arn" {
  description = "ARN of the private S3 website bucket"
  type        = string
}
