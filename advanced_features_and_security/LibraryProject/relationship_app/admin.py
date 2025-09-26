from django.contrib import admin
from .models import Author, Book, Library, UserProfile

# Register your models here.

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    """Admin configuration for Author model"""
    list_display = ['name', 'book_count']
    search_fields = ['name']
    ordering = ['name']
    
    def book_count(self, obj):
        return obj.book_set.count()
    book_count.short_description = 'Number of Books'


@admin.register(Book) 
class BookAdmin(admin.ModelAdmin):
    """Admin configuration for Book model"""
    list_display = ['title', 'author']
    list_filter = ['author']
    search_fields = ['title', 'author__name']
    ordering = ['title']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('author')


@admin.register(Library)
class LibraryAdmin(admin.ModelAdmin):
    """Admin configuration for Library model"""
    list_display = ['name', 'book_count']
    search_fields = ['name']
    filter_horizontal = ['books']  # Better interface for ManyToMany fields
    
    def book_count(self, obj):
        return obj.books.count()
    book_count.short_description = 'Number of Books'


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    """Admin configuration for UserProfile model"""
    list_display = ['user', 'role']
    list_filter = ['role']
    search_fields = ['user__username', 'user__email']
