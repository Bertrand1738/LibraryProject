#!/usr/bin/env python
import os
import sys
import django

# Add the project directory to Python path
project_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(project_dir)

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'LibraryProject.settings')
django.setup()

from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType
from bookshelf.models import Book

# Get all permissions for the Book model
book_content_type = ContentType.objects.get_for_model(Book)
permissions = Permission.objects.filter(content_type=book_content_type)

print("Available permissions for Book model:")
for perm in permissions:
    print(f"  - {perm.content_type.app_label}.{perm.codename}: {perm.name}")

print("\nLooking for bookshelf.can_view permission...")
try:
    can_view_perm = Permission.objects.get(content_type__app_label='bookshelf', codename='can_view')
    print(f"Found: {can_view_perm.content_type.app_label}.{can_view_perm.codename}")
except Permission.DoesNotExist:
    print("bookshelf.can_view permission not found!")
    print("Available bookshelf permissions:")
    bookshelf_perms = Permission.objects.filter(content_type__app_label='bookshelf')
    for perm in bookshelf_perms:
        print(f"  - {perm.content_type.app_label}.{perm.codename}: {perm.name}")