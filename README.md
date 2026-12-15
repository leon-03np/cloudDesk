# cloudDesk - SaaS Application

## Project Overview
cloudDesk is a simple Flask-based SaaS application.
It provides a home endpoint and a health-check endpoint.

## Technologies Used
- Python
- Flask
- Pytest
- Docker
- Git and GitHub
- GitHub Actions
- Terraform

## Run Locally
Activate the virtual environment:

    source venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Start the application:

    python app.py

Open http://localhost:5000 in your browser.

## Automated Testing
Run the tests:

    pytest -v

## Docker
Build the Docker image:

    docker build -t clouddesk .

Run the container:

    docker run -d --name clouddesk-test -p 5000:5000 clouddesk

Check application health:

    curl http://localhost:5000/health

## CI/CD
GitHub Actions automatically runs tests, checks Python syntax,
builds the Docker image and validates Terraform configuration
when changes are pushed to the main branch.

## Infrastructure
Terraform configuration files are stored in the terraform directory.

## Application Endpoints
- `/` - Application welcome message
- `/health` - Application health status
