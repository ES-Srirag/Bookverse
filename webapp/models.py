from django.db import models

# Create your models here.
class RegistrationDb(models.Model):
    Name = models.CharField(max_length=100, null=True, blank=True)
    Password = models.CharField(max_length=100, null=True, blank=True)
    Confirm_Password = models.CharField(max_length=100, null=True, blank=True)
    Email = models.EmailField(max_length=100, null=True, blank=True)

class ContactDb(models.Model) :
    Name = models.CharField(max_length=100, null=True, blank=True)
    Contact = models.EmailField(max_length=100, null=True, blank=True)
    Subject = models.CharField(max_length=100, null=True, blank=True)
    Message = models.CharField(max_length=100, null=True, blank=True)

class CartDb(models.Model):
    Username = models.CharField(max_length=100, null=True, blank=True)
    BookName = models.CharField(max_length=100, null=True, blank=True)
    Quantity = models.IntegerField(null=True, blank=True)
    Price = models.IntegerField(null=True, blank=True)
    TotalPrice = models.IntegerField(null=True, blank=True)
    Book_Image = models.ImageField(upload_to="Cart_Images", null=True, blank=True)

class CheckoutDb(models.Model):
    First_Name = models.CharField(max_length=100, null=True, blank=True)
    Last_Name = models.CharField(max_length=100, null=True, blank=True)
    Country = models.CharField(max_length=100, null=True, blank=True)
    Address1 = models.CharField(max_length=200, null=True, blank=True)
    Address2 = models.CharField(max_length=200, null=True, blank=True)
    City = models.CharField(max_length=100, null=True, blank=True)
    Zipcode = models.CharField(max_length=50, null=True, blank=True)
    Phone = models.CharField(max_length=20, null=True, blank=True)
    Email = models.EmailField(max_length=100, null=True, blank=True)