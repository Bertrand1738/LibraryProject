#!/usr/bin/env python
import os
import sys
import django

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'LibraryProject.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission

User = get_user_model()

# Get the most recent user (likely the one having issues)
try:
    user = User.objects.latest('date_joined')
    print(f"Checking permissions for user: {user.username} (ID: {user.id})")
    print(f"User created: {user.date_joined}")
    print()
    
    # Check user permissions
    user_permissions = user.user_permissions.all()
    print("Direct user permissions:")
    if user_permissions:
        for perm in user_permissions:
            print(f"  - {perm.content_type.app_label}.{perm.codename}: {perm.name}")
    else:
        print("  No direct permissions assigned")
    print()
    
    # Check if user has bookshelf.can_view permission
    has_can_view = user.has_perm('bookshelf.can_view')
    print(f"Has 'bookshelf.can_view' permission: {has_can_view}")
    
    # Check all permissions the user has (including groups)
    all_permissions = user.get_all_permissions()
    print(f"\nAll permissions (including groups): {len(all_permissions)}")
    bookshelf_perms = [p for p in all_permissions if p.startswith('bookshelf.')]
    if bookshelf_perms:
        print("Bookshelf permissions:")
        for perm in sorted(bookshelf_perms):
            print(f"  - {perm}")
    else:
        print("No bookshelf permissions found")

except User.DoesNotExist:
    print("No users found in the system")