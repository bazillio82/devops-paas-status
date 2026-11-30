# DevOps PaaS Status

A simple Flask application deployed to Microsoft Azure App Service as part of the DevOps PaaS assignment.

## Project

The application provides a simple status page and health-check endpoint.

### Stack

- Python 3.14
- Flask
- Gunicorn
- HTML / CSS
- Git / GitHub
- GitHub Actions
- Microsoft Azure App Service
- OIDC authentication for CI/CD

## Endpoints

- `/` - application status page
- `/health` - health check endpoint

Example health response:

```json
{
  "service": "devops-paas-status",
  "status": "healthy"
}