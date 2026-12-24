resource "aws_ses_email_identity" "sender" {
  email = var.sender_email
}

resource "aws_ses_email_identity" "owner" {
  count = var.owner_email == var.sender_email ? 0 : 1

  email = var.owner_email
}
