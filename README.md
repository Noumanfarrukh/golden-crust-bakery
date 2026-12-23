
# Golden Crust Bakery - Menu Management System

## Project Description

Golden Crust Bakery is a Django-based menu management system developed to manage bakery categories and menu items.

The system allows administrators to manage bakery products, their descriptions, prices, categories, and availability through Django Admin.

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS

## Features

- Manage bakery categories.
- Manage bakery menu items.
- Assign products to categories.
- Set product prices and availability.
- View and search products through Django Admin.
- Generate sample bakery products using a custom Django management command.
- Display bakery products on a homepage.
- View individual product details.

## Project Structure

- menu/ - Django application
- models.py - Database models
- views.py - Application views
- admin.py - Django Admin configuration
- urls.py - Application URL configuration
- management/commands/seed_menu.py - Sample data generation command
- templates/ - HTML templates
- static/ - CSS files
- db.sqlite3 - SQLite database

## Installation and Setup

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the project directory:

   cd "Bakery Project"

3. Create a virtual environment:

   python -m venv venv

4. Activate the virtual environment:

   Windows PowerShell:

   .\venv\Scripts\Activate.ps1

5. Install Django:

   pip install django

6. Apply database migrations:

   python manage.py migrate

7. Generate sample bakery products:

   python manage.py seed_menu

8. Start the development server:

   python manage.py runserver

9. Open the application:

   http://127.0.0.1:8000/

## Django Admin

Access the administration panel:

http://127.0.0.1:8000/admin/

Create your own administrator account using:

python manage.py createsuperuser

## Sample Data

The project includes four bakery categories and approximately 20 sample menu items.

## Author

Internship Project
