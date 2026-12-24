output "lambda_function_arn" {
  description = "ARN of the contact form Lambda function"
  value       = aws_lambda_function.contact.arn
}

output "lambda_function_name" {
  description = "Name of the contact form Lambda function"
  value       = aws_lambda_function.contact.function_name
}

output "lambda_invoke_arn" {
  description = "Invocation ARN for API Gateway"
  value       = aws_lambda_function.contact.invoke_arn
}
