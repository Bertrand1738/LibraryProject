# Django LibraryProject - Requirements Guide

## Requirements Files Overview

This project includes three different requirements files for different deployment scenarios:

### 📋 `requirements.txt` - Complete Requirements

Contains all packages currently used in the development environment. Use this for a complete setup matching your current environment.

```bash
pip install -r requirements.txt
```

### 🚀 `requirements-prod.txt` - Production Requirements (Minimal)

Contains only essential packages needed for production deployment. Recommended for production environments to minimize dependencies and security surface.

```bash
pip install -r requirements-prod.txt
```

### 🛠️ `requirements-dev.txt` - Development Requirements

Contains production requirements plus development tools like Jupyter, API frameworks, and additional utilities. Recommended for development environments.

```bash
pip install -r requirements-dev.txt
```

## Installation Instructions

### For Production Deployment:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install production requirements
pip install -r requirements-prod.txt

# Set up database
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic
```

### For Development Setup:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# Install development requirements
pip install -r requirements-dev.txt

# Set up database
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

## Key Dependencies Explained

### Core Framework

- **Django 4.2.24**: Main web framework
- **asgiref**: ASGI support for Django

### Security

- **django-csp**: Content Security Policy middleware
- **bcrypt**: Password hashing
- **cryptography**: Cryptographic recipes and primitives
- **PyJWT**: JSON Web Token implementation

### Database

- **psycopg2-binary**: PostgreSQL adapter (production recommended)
- **mysqlclient**: MySQL adapter (development/alternative)

### Caching & Performance

- **redis**: Redis client
- **django-redis**: Django cache backend using Redis

### Configuration

- **python-decouple**: Configuration management
- **python-dotenv**: Environment variable management

### Development Tools (dev requirements only)

- **ipython**: Enhanced Python shell
- **jupyter**: Jupyter notebook support
- **djangorestframework**: REST API framework
- **pandas/numpy**: Data analysis tools

## Environment Variables

Make sure to set up your environment variables (create a `.env` file):

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
# Add other configuration as needed
```

## Notes

- The requirements are pinned to specific versions for consistency
- For production, consider using `requirements-prod.txt` to minimize dependencies
- Always use a virtual environment to avoid conflicts
- Update package versions periodically for security patches
