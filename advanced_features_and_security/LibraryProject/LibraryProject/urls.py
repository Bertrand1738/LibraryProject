"""
URL configuration for LibraryProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from django.http import HttpResponse

def home_view(request):
    """
    Home page view that provides navigation to different apps
    """
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>LibraryProject - Secure Django Application</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
            .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #2c3e50; border-bottom: 3px solid #3498db; padding-bottom: 10px; }
            .nav-card { background: #ecf0f1; padding: 20px; margin: 15px 0; border-radius: 5px; border-left: 4px solid #3498db; }
            .nav-card h3 { margin-top: 0; color: #2c3e50; }
            .nav-card a { color: #3498db; text-decoration: none; font-weight: bold; }
            .nav-card a:hover { text-decoration: underline; }
            .security-badge { background: #27ae60; color: white; padding: 4px 8px; border-radius: 3px; font-size: 12px; }
            .info { background: #d5dbdb; padding: 15px; border-radius: 5px; margin: 20px 0; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🏛️ LibraryProject <span class="security-badge">🔒 HTTPS Secured</span></h1>
            
            <p>Welcome to the LibraryProject - a comprehensive Django application demonstrating advanced security features and best practices.</p>
            
            <div class="nav-card">
                <h3>📚 Bookshelf Application</h3>
                <p>Manage your book collection with advanced security features, custom user authentication, and role-based permissions.</p>
                <a href="/bookshelf/">🔗 Access Bookshelf App</a>
            </div>
            
            <div class="nav-card">
                <h3>👥 Relationship Management</h3>
                <p>Explore database relationships and advanced Django ORM queries.</p>
                <a href="/relationship_app/">🔗 Access Relationship App</a>
            </div>
            
            <div class="nav-card">
                <h3>⚙️ Administration</h3>
                <p>Django admin interface for managing users, permissions, and application data.</p>
                <a href="/admin/">🔗 Admin Panel</a>
            </div>
            
            <div class="info">
                <h4>🔒 Security Features Implemented:</h4>
                <ul>
                    <li>✅ HTTPS Enforcement & Secure Redirects</li>
                    <li>✅ HTTP Strict Transport Security (HSTS)</li>
                    <li>✅ Content Security Policy (CSP)</li>
                    <li>✅ Secure Cookie Configuration</li>
                    <li>✅ XSS & CSRF Protection</li>
                    <li>✅ Clickjacking Prevention</li>
                    <li>✅ Custom User Authentication</li>
                    <li>✅ Role-Based Access Control</li>
                </ul>
            </div>
            
            <div class="info">
                <h4>📝 Development Notes:</h4>
                <p><strong>Debug Mode:</strong> Currently running in development mode with relaxed security settings.</p>
                <p><strong>Production Deployment:</strong> Set DEBUG=False and configure proper ALLOWED_HOSTS for production.</p>
                <p><strong>HTTPS:</strong> Security features will be automatically enabled in production environment.</p>
            </div>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)

urlpatterns = [
    # Root URL - Home page
    path('', home_view, name='home'),
    
    # Admin interface
    path('admin/', admin.site.urls),
    
    # Include relationship_app URLs
    # This means URLs starting with 'relationship_app/' will be handled by our app
    path('relationship_app/', include('relationship_app.urls')),
    
    # Include bookshelf URLs with permissions
    path('bookshelf/', include('bookshelf.urls')),
    
    # Django's built-in authentication URLs (login, logout, password reset, etc.)
    path('accounts/', include('django.contrib.auth.urls')),
]
