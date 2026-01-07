from django.db import models

# Create your models here
class Category(models.Model):
    category_name = models.CharField(max_length=100,null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    cover_image = models.ImageField(upload_to='category_images/', null=True, blank=True)

class BookDb(models.Model):
    title = models.CharField(max_length=150,null=True, blank=True)
    author = models.CharField(max_length=100,null=True, blank=True)
    category = models.CharField(max_length=100,null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2,null=True, blank=True)
    publisher = models.CharField(max_length=100,null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    book_images = models.ImageField(upload_to='book_images/', null=True, blank=True)