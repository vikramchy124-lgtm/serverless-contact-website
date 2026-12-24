output "website_bucket_name" {
  description = "Private S3 website bucket name"
  value       = module.s3.bucket_name
}

output "cloudfront_website_url" {
  description = "Public website URL"
  value       = "https://${module.cloudfront.cloudfront_domain_name}"
}

output "cloudfront_distribution_id" {
  description = "CloudFront distribution ID"
  value       = module.cloudfront.cloudfront_distribution_id
}

output "lambda_function_name" {
  description = "Contact form Lambda function name"
  value       = module.lambda.lambda_function_name
}

output "lambda_function_arn" {
  description = "Contact form Lambda function ARN"
  value       = module.lambda.lambda_function_arn
}
output "contact_api_endpoint" {
  description = "Contact form API Gateway endpoint"
  value       = module.api_gateway.api_endpoint
}
