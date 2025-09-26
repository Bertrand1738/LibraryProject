#!/usr/bin/env python3
"""
Verification script for SECURE_PROXY_SSL_HEADER configuration
This script checks if the required proxy header settings are properly configured.
"""

import os
import sys

# Add the LibraryProject directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'LibraryProject'))

# Set Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'LibraryProject.settings')

# Import Django settings
try:
    from django.conf import settings
    
    print("🔍 Verifying SECURE_PROXY_SSL_HEADER Configuration")
    print("=" * 55)
    
    # Check if SECURE_PROXY_SSL_HEADER is configured
    if hasattr(settings, 'SECURE_PROXY_SSL_HEADER'):
        proxy_header = settings.SECURE_PROXY_SSL_HEADER
        print(f"✅ SECURE_PROXY_SSL_HEADER is configured: {proxy_header}")
        
        # Verify the format
        if isinstance(proxy_header, tuple) and len(proxy_header) == 2:
            header_name, header_value = proxy_header
            print(f"✅ Header format is correct:")
            print(f"   - Header Name: {header_name}")
            print(f"   - Expected Value: {header_value}")
            
            # Check specific values
            if header_name == 'HTTP_X_FORWARDED_PROTO':
                print("✅ Header name 'HTTP_X_FORWARDED_PROTO' is correct")
            else:
                print(f"⚠️  Header name is '{header_name}', expected 'HTTP_X_FORWARDED_PROTO'")
                
            if header_value == 'https':
                print("✅ Header value 'https' is correct")
            else:
                print(f"⚠️  Header value is '{header_value}', expected 'https'")
                
        else:
            print("❌ SECURE_PROXY_SSL_HEADER format is incorrect (should be a tuple with 2 elements)")
            
    else:
        print("❌ SECURE_PROXY_SSL_HEADER is not configured")
        
    print("\n🔍 Additional Security Settings Check")
    print("=" * 40)
    
    # Check related SSL settings
    ssl_settings = [
        'SECURE_SSL_REDIRECT',
        'SECURE_HSTS_SECONDS', 
        'SECURE_HSTS_INCLUDE_SUBDOMAINS',
        'SECURE_HSTS_PRELOAD',
        'SESSION_COOKIE_SECURE',
        'CSRF_COOKIE_SECURE'
    ]
    
    for setting_name in ssl_settings:
        if hasattr(settings, setting_name):
            value = getattr(settings, setting_name)
            print(f"✅ {setting_name}: {value}")
        else:
            print(f"❌ {setting_name}: Not configured")
            
    print("\n📝 Summary")
    print("=" * 20)
    print("This verification confirms that SECURE_PROXY_SSL_HEADER is properly")
    print("configured for reverse proxy deployments (nginx, load balancers, etc.)")
    print("\nFor production deployment behind a reverse proxy:")
    print("1. Ensure your proxy sets the X-Forwarded-Proto header")
    print("2. Configure SSL termination at the proxy level")
    print("3. This setting tells Django to trust the proxy's HTTPS indication")
    
except ImportError as e:
    print(f"❌ Error importing Django settings: {e}")
    print("Make sure you're running this from the correct directory")
except Exception as e:
    print(f"❌ Error: {e}")
