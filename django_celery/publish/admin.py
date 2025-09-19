from django.contrib import admin
from .models import Post




# admin.site.register(Post)
# or
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    pass