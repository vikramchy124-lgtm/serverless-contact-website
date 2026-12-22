# Serverless Contact Website

### A personal portfolio website built with AWS.

This project is a personal portfolio website with a contact form that allows visitors to send me messages. I am building it using AWS services so that the website can run without needing to manage a traditional server.

## Architecture

The diagram below shows how the different AWS services connect to handle website traffic and contact form submissions.

![AWS Serverless Website Architecture](docs/architecture.webp)

## How It Works

1. Visitors open the website through CloudFront.
2. The website files are stored in Amazon S3.
3. When someone submits the contact form, API Gateway receives the request.
4. AWS Lambda processes the information using Python.
5. Amazon SES sends an email notification.
6. CloudWatch keeps track of application logs.

## Technologies Used

- **AWS S3** – Stores the website files.
- **CloudFront** – Delivers the website to visitors.
- **API Gateway** – Handles contact form requests.
- **AWS Lambda** – Runs the backend code.
- **Amazon SES** – Sends email notifications.
- **IAM** – Manages AWS permissions.
- **CloudWatch** – Monitors application logs.
- **Terraform** – Used to manage infrastructure.
- **Python** – Backend development.
- **HTML, CSS and JavaScript** – Website development.
- **Pytest** – Backend testing.
- **GitHub Actions** – Planned for automation.

## Main Features

- Clean and responsive portfolio website.
- Contact form for visitors.
- Python backend running on Lambda.
- Form validation and error handling.
- Email notification functionality.
- Infrastructure planned using Terraform.

## Testing

I have added automated tests to check how the backend handles different situations, including valid submissions, missing information, invalid email addresses, and email service failures.

**Current result: 6 tests passing.**

## Security

- Validates form information before processing.
- Uses IAM permissions to control AWS access.
- Keeps sensitive files out of GitHub.
- Does not store AWS credentials in the project.

## Project Progress

- Frontend website: Created
- Python Lambda backend: Created
- Backend tests: 6 passing
- Project documentation: Complete
- Terraform infrastructure: Not yet implemented
- AWS deployment: Pending
- GitHub Actions CI/CD: Planned

---

**Project Type:** AWS Serverless Portfolio Project

**Technologies:** AWS | Python | Terraform | HTML | CSS | JavaScript | GitHub Actions