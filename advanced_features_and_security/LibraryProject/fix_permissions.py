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
from django.contrib.contenttypes.models import ContentType
from bookshelf.models import Book

User = get_user_model()

def assign_permissions_to_user(username):
    """Assign book management permissions to a specific user"""
    try:
        user = User.objects.get(username=username)
        print(f"Assigning permissions to user: {user.username}")
        
        # Get book content type
        book_content_type = ContentType.objects.get_for_model(Book)
        
        # List of permissions to assign
        permission_codenames = ['can_view', 'can_create', 'can_edit', 'can_delete']
        
        assigned_permissions = []
        for codename in permission_codenames:
            try:
                permission = Permission.objects.get(
                    codename=codename, 
                    content_type=book_content_type
                )
                user.user_permissions.add(permission)
                assigned_permissions.append(f'bookshelf.{codename}')
                print(f"  ✓ Assigned: bookshelf.{codename}")
            except Permission.DoesNotExist:
                print(f"  ✗ Permission not found: {codename}")
        
        print(f"\nSuccessfully assigned {len(assigned_permissions)} permissions to {username}")
        
        # Verify the assignment
        print("\nVerification - User now has permissions:")
        for perm_name in assigned_permissions:
            has_perm = user.has_perm(perm_name)
            status = "✓" if has_perm else "✗"
            print(f"  {status} {perm_name}: {has_perm}")
            
    except User.DoesNotExist:
        print(f"User '{username}' not found")

def assign_permissions_to_all_users():
    """Assign permissions to all users"""
    users = User.objects.all()
    print(f"Found {users.count()} users")
    
    for user in users:
        print(f"\n--- Processing user: {user.username} ---")
        assign_permissions_to_user(user.username)

if __name__ == "__main__":
    print("Book Management Permission Assignment Tool")
    print("=" * 50)
    
    # Assign to all users
    assign_permissions_to_all_users()