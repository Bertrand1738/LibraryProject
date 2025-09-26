#!/usr/bin/env python
"""
Script to assign bookshelf permissions to the admin user
"""
import os
import sys
import django

# Add the project directory to Python path
project_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(project_dir)

# Set Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'LibraryProject.settings')

# Setup Django
django.setup()

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType
from bookshelf.models import Book

def assign_permissions():
    """Assign bookshelf permissions to admin user"""
    User = get_user_model()
    
    try:
        # Get the admin user
        admin_user = User.objects.get(username='admin')
        print(f"Found admin user: {admin_user.username}")
        
        # Get the content type for Book model
        book_content_type = ContentType.objects.get_for_model(Book)
        
        # Get or create custom permissions
        permissions_to_assign = [
            ('can_view', 'Can view book'),
            ('can_create', 'Can create book'),
            ('can_edit', 'Can edit book'),
            ('can_delete', 'Can delete book'),
        ]
        
        for perm_codename, perm_name in permissions_to_assign:
            try:
                permission, created = Permission.objects.get_or_create(
                    codename=perm_codename,
                    name=perm_name,
                    content_type=book_content_type,
                )
                
                # Assign permission to admin user
                admin_user.user_permissions.add(permission)
                
                status = "Created and assigned" if created else "Assigned existing"
                print(f"✅ {status}: {perm_name}")
                
            except Exception as e:
                print(f"❌ Error with permission '{perm_name}': {e}")
        
        print(f"\n🎯 Summary:")
        print(f"   User: {admin_user.username}")
        print(f"   Permissions assigned: {admin_user.user_permissions.count()}")
        print(f"   Is superuser: {admin_user.is_superuser}")
        print(f"   Is staff: {admin_user.is_staff}")
        
        # Test permission checking
        print(f"\n🔍 Permission Check:")
        for perm_codename, perm_name in permissions_to_assign:
            has_perm = admin_user.has_perm(f'bookshelf.{perm_codename}')
            print(f"   bookshelf.{perm_codename}: {'✅' if has_perm else '❌'}")
        
    except User.DoesNotExist:
        print("❌ Admin user not found. Please create a superuser first.")
        print("   Run: python create_superuser.py")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == '__main__':
    assign_permissions()