output "sender_identity_arn" {
  description = "ARN of the verified SES sender identity"
  value       = aws_ses_email_identity.sender.arn
}

output "sender_email" {
  description = "SES sender email address"
  value       = aws_ses_email_identity.sender.email
}

output "owner_email" {
  description = "Email address receiving contact messages"
  value       = var.owner_email
}
