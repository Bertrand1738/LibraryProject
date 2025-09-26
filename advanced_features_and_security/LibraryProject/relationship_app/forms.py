"""
Forms for relationship_app

This module contains Django forms for the relationship_app.
Forms provide server-side validation and HTML generation.
"""

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from .models import Book, Author, Library

# Get the custom user model
User = get_user_model()


class CustomUserCreationForm(UserCreationForm):
    """
    Custom user registration form that works with our CustomUser model.
    Extends Django's UserCreationForm to use our custom user model.
    """
    email = forms.EmailField(
        required=False,
        help_text='Optional. Enter a valid email address.',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email (optional)'
        })
    )
    
    class Meta:
        model = User  # Use our custom user model
        fields = ('username', 'email', 'password1', 'password2')
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add CSS classes to form fields
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter username'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm password'
        })


class BookForm(forms.ModelForm):
    """
    Form for creating and editing books.
    
    Uses ModelForm which automatically generates form fields
    based on the Book model's fields.
    """
    
    class Meta:
        model = Book
        fields = ['title', 'author']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter book title',
                'required': True,
            }),
            'author': forms.Select(attrs={
                'class': 'form-control',
                'required': True,
            }),
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].label = 'Book Title'
        self.fields['author'].label = 'Author'
        self.fields['author'].queryset = Author.objects.all().order_by('name')


class AuthorForm(forms.ModelForm):
    """
    Form for creating and editing authors.
    """
    
    class Meta:
        model = Author
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter author name',
                'required': True,
                'maxlength': 100,
            }),
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].label = 'Author Name'
        
    def clean_name(self):
        """
        Validate that author name doesn't already exist (case-insensitive).
        """
        name = self.cleaned_data.get('name')
        if name:
            # Check if author already exists (case-insensitive)
            existing_author = Author.objects.filter(name__iexact=name)
            if self.instance and self.instance.pk:
                # Exclude current instance when editing
                existing_author = existing_author.exclude(pk=self.instance.pk)
            
            if existing_author.exists():
                raise forms.ValidationError(
                    f"An author with the name '{name}' already exists."
                )
        return name


class LibraryForm(forms.ModelForm):
    """
    Form for creating and editing libraries.
    """
    
    class Meta:
        model = Library
        fields = ['name', 'books']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter library name',
                'required': True,
                'maxlength': 100,
            }),
            'books': forms.CheckboxSelectMultiple(attrs={
                'class': 'form-check-input',
            }),
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].label = 'Library Name'
        self.fields['books'].label = 'Select Books for this Library'
        self.fields['books'].queryset = Book.objects.all().order_by('title')
        self.fields['books'].required = False  # Libraries can exist without books


class BookSearchForm(forms.Form):
    """
    Form for searching books by title or author.
    """
    
    SEARCH_CHOICES = [
        ('all', 'All Fields'),
        ('title', 'Title Only'),
        ('author', 'Author Only'),
    ]
    
    query = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search books...',
        }),
        label='Search Query'
    )
    
    search_type = forms.ChoiceField(
        choices=SEARCH_CHOICES,
        required=False,
        initial='all',
        widget=forms.Select(attrs={
            'class': 'form-control',
        }),
        label='Search In'
    )