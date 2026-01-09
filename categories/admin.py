# categories/admin.py
from django.contrib import admin
from .models import Category, Tag

# Method 1: Using admin.site.register()
admin.site.register(Category)
admin.site.register(Tag)