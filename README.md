# UMS - User Management System

A comprehensive Django-based web application featuring user management, blog posts, employee management, e-commerce functionality, and email services.

## Features

### 🔐 User Management
- User registration and authentication
- Profile management
- Social authentication support (via Django Allauth)

### 📝 Blog
- Create, read, update, and delete blog posts
- Author attribution
- Topics and categories
- Reading time estimation
- Image support

### 👥 Employee Management
- Employee CRUD operations
- Employee listing and details
- Employee data management

### 🛒 E-commerce (Shop)
- Product catalog
- Product details
- Shopping cart functionality
- Product management

### 📧 Email Services
- Send single emails
- Bulk email functionality
- Email dashboard

## Tech Stack

- **Framework**: Django
- **Authentication**: Django Allauth
- **Frontend**: HTML Templates, CSS
- **Database**: SQLite (development)

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/rahulbisht1301/ums_proj.git
   cd ums_proj
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # source venv/bin/activate  # On Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install django
   pip install django-allauth
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Open your browser and navigate to `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## Project Structure

```
ums/
├── blog/                 # Blog application
├── employees/            # Employee management
├── shop/                 # E-commerce functionality
├── users/                # User management
├── work_with_mails/      # Email services
├── ums/                  # Main project settings
├── templates/            # Global templates
├── manage.py             # Django management script
└── add_*.py              # Utility scripts
```

## Apps Overview

### Blog App
- Models: Post (with author, topic, image, read time)
- URLs: `/blog/`
- Templates: post_list.html, post_detail.html

### Employees App
- CRUD operations for employees
- URLs: `/employees/`
- Templates: employee_list.html, employee_form.html, employee_confirm_delete.html

### Shop App
- Product management and shopping cart
- URLs: `/shop/`
- Templates: product_list.html, product_detail.html, cart.html

### Users App
- User registration and profile management
- Custom user models
- Templates: register.html, user_list.html, user_form.html

### Work with Mails App
- Email sending functionality
- Dashboard for email management
- Templates: send_single_email.html, send_bulk_email.html, email_dashboard.html

## Configuration

Key settings are located in `ums/settings.py`:
- Database configuration
- Installed apps
- Authentication backends (Allauth)
- Static files configuration
- Email backend settings

## Contributing

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add some feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

## License

This project is open source and available under the MIT License.

## Author

Rahul Bisht - [GitHub](https://github.com/rahulbisht1301)

## Acknowledgments

- Django Framework
- Django Allauth for authentication
- All contributors and supporters
