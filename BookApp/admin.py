from django.contrib import admin
from BookApp.models import Category, BookDb

# Register your models here.
admin.site.register(Category)
admin.site.register(BookDb)