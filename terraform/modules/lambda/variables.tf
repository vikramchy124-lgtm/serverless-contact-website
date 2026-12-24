variable "function_name" {
  description = "AWS Lambda function name"
  type        = string
}

variable "sender_email" {
  description = "Verified SES sender email address"
  type        = string
}

variable "owner_email" {
  description = "Website owner's email address"
  type        = string
}

variable "allowed_origin" {
  description = "Website origin allowed to call the API"
  type        = string
}
