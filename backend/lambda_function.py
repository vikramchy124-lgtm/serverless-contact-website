
import json
import os
import re
import boto3

# AWS SES configuration
ses = boto3.client(
    "ses",
    region_name=os.environ.get("AWS_REGION", "us-east-1")
)

SENDER_EMAIL = os.environ["SENDER_EMAIL"]
OWNER_EMAIL = os.environ["OWNER_EMAIL"]


def response(status_code, message):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": os.environ.get(
                "ALLOWED_ORIGIN", "http://localhost:5500"
            ),
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Allow-Methods": "POST,OPTIONS"
        },
        "body": json.dumps({"message": message})
    }


def lambda_handler(event, context):
    try:
        if not isinstance(event, dict):
            return response(400, "Invalid request.")

        body = event.get("body")

        if isinstance(body, str):
            data = json.loads(body)
        elif isinstance(body, dict):
            data = body
        else:
            return response(400, "Invalid request body.")

        if not isinstance(data, dict):
            return response(400, "Invalid request body.")

        name = data.get("name")
        email = data.get("email")
        message = data.get("message")

        if not all(isinstance(value, str) for value in [name, email, message]):
            return response(400, "All fields must be text.")

        name = name.strip()
        email = email.strip()
        message = message.strip()

        # Validate input
        if not name or not email or not message:
            return response(400, "All fields are required.")

        if len(name) > 100 or len(email) > 254 or len(message) > 5000:
            return response(400, "Input exceeds allowed length.")

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            return response(400, "Invalid email address.")

        # Send notification to website owner
        ses.send_email(
            Source=SENDER_EMAIL,
            Destination={"ToAddresses": [OWNER_EMAIL]},
            Message={
                "Subject": {
                    "Data": "New Website Contact Message"
                },
                "Body": {
                    "Text": {
                        "Data": (
                            f"Name: {name}\n"
                            f"Email: {email}\n\n"
                            f"Message:\n{message}"
                        )
                    }
                }
            }
        )

        return response(200, "Your message has been sent successfully.")

    except json.JSONDecodeError:
        return response(400, "Invalid JSON.")

    except Exception:
        print("Contact form processing failed.")
        return response(500, "Unable to send your message.")
