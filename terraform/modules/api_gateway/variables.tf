variable "lambda_function_arn" {
  description = "ARN of the contact form Lambda function"
  type        = string
}

variable "lambda_invoke_arn" {
  description = "Invocation ARN of the Lambda function"
  type        = string
}

variable "allowed_origin" {
  description = "Website origin allowed to call the API"
  type        = string
}
