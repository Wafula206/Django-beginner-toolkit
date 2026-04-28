from django.db import models
from django.utils import timezone

class Greeting(models.Model):
    """Stores each visitor's greeting in the database"""
    name = models.CharField(max_length=100, help_text="Visitor's name")
    message = models.TextField(default="Welcome to Django!")
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        """How this object appears in admin panel"""
        return f"{self.name} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"
    
    class Meta:
        ordering = ['-created_at']  # Show newest first