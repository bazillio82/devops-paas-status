# DevOps PaaS Status

Simple Flask application created as part of the DevOps PaaS assignment.

## Stack

- Python
- Flask
- Gunicorn
- HTML / CSS
- Azure App Service

## Endpoints

- `/` - application status page
- `/health` - health check endpoint

## Local run

Install dependencies:

pip install -r requirements.txt

Run with Gunicorn:

gunicorn --bind 0.0.0.0:8000 app:app

Health check:

curl http://127.0.0.1:8000/health

## Deployment

Target platform: Azure App Service