from django.contrib import admin
from .models import Greeting

@admin.register(Greeting)
class GreetingAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')  # Columns in admin list view
    list_filter = ('created_at',)           # Filter sidebar
    search_fields = ('name',)               # Search box