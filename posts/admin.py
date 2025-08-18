# posts/admin.py
from django.contrib import admin
from .models import Post

class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    readonly_fields = ('summary', 'created_at',) # Both are now read-only

    fieldsets = (
        (None, {
            'fields': ('title', 'content')
        }),
        ('AI Generated Content', {
            'fields': ('summary', 'created_at')
        }),
    )

admin.site.register(Post, PostAdmin)
