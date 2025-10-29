from django.db import models

# Create your models here.

class Product (models.Model):
    name = models.CharField(max_length=120)
    price = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Article(models.Model):
    """A model similar to Product with an optional description."""
    name = models.CharField(max_length=120)
    price = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
