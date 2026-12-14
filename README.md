
# 🍕 Pizza House - Azure Web App

A responsive pizza restaurant menu built with Python Flask.

## Features

- Modern responsive website
- Pizza menu with prices in EUR
- Pizza categories
- Interactive category filtering
- REST API menu endpoint
- Health check endpoint
- Azure App Service deployment
- GitHub Actions CI/CD

## Technology

- Python 3.12
- Flask
- HTML5
- CSS3
- JavaScript
- Gunicorn
- Microsoft Azure App Service

## Run locally

Clone the repository:

    git clone https://github.com/YOUR_USERNAME/pizza-restaurant-webapp.git

Enter the project directory:

    cd pizza-restaurant-webapp

Create a virtual environment:

    python -m venv .venv

Activate it:

Windows:

    .venv\Scripts\activate

Linux/macOS:

    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Start the application:

    python app.py

Open:

    http://localhost:8000

## API endpoints

Homepage:

    /

Pizza menu API:

    /api/menu

Health check:

    /health

## Azure deployment

1. Create a Linux Azure App Service.
2. Select Python 3.12.
3. Add the startup command:

   gunicorn --bind=0.0.0.0:8000 --timeout 600 app:app

4. Configure GitHub repository secrets.
5. Push your code to the main branch.
6. GitHub Actions will deploy automatically.

## License

MIT
