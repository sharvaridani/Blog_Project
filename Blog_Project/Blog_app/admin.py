
# Register your models here.
from django.contrib import admin
from .models import Post, Author

admin.site.register(Post)
admin.site.register(Author)


class PostAdmin(admin.ModelAdmin):
    # Columns to display in admin list view
    list_display = ['title', 'content', 'author', 'updated_at', 'created_at']

    # Enable search bar
    search_fields = ['title', 'content']

    # Add filters on right side
    list_filter = ['author', 'created_at']

    # Default ordering
    ordering = ['-created_at']


# Register model with custom admin
