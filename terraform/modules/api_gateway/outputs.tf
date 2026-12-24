output "api_endpoint" {
  description = "Base URL of the contact form API"
  value       = aws_apigatewayv2_api.contact.api_endpoint
}

output "api_id" {
  description = "ID of the API Gateway HTTP API"
  value       = aws_apigatewayv2_api.contact.id
}
