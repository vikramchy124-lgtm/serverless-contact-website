module "s3" {
  source = "./modules/s3"

  bucket_name = var.website_bucket_name
}

module "cloudfront" {
  source = "./modules/cloudfront"

  origin_domain_name = module.s3.bucket_regional_domain_name
  bucket_id          = module.s3.bucket_name
  bucket_arn         = module.s3.bucket_arn
}

module "lambda" {
  source = "./modules/lambda"

  function_name = var.lambda_function_name
  sender_email  = var.sender_email
  owner_email   = var.owner_email

  allowed_origin = "https://${module.cloudfront.cloudfront_domain_name}"
}
module "api_gateway" {
  source = "./modules/api_gateway"

  lambda_function_arn = module.lambda.lambda_function_arn
  lambda_invoke_arn   = module.lambda.lambda_invoke_arn

  allowed_origin = "https://${module.cloudfront.cloudfront_domain_name}"
}
module "ses" {
  source = "./modules/ses"

  sender_email = var.sender_email
  owner_email  = var.owner_email
}
