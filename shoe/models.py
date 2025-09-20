from django.db import models
from django.conf import settings

class NavbarLink(models.Model):
    name = models.CharField(max_length=100)
    url = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

class ContactInfo(models.Model):
    landline = models.CharField(max_length=50, blank=True)
    whatsapp = models.CharField(max_length=50, blank=True)
    email = models.EmailField()
    address = models.TextField()

    def __str__(self):
        return self.email

class FooterLink(models.Model):
    section = models.CharField(max_length=50)   # Shop, Info, etc
    name = models.CharField(max_length=100)
    url = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.section}: {self.name}"

class SocialLink(models.Model):
    platform = models.CharField(max_length=50)  # Facebook, Twitter etc
    url = models.URLField()

    def __str__(self):
        return self.platform
    
# Homepage and category page


class Banner(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    image = models.ImageField(upload_to="banners/")
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.title


class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="categories/", blank=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(Category, related_name="products", on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    mrp = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="products/")
    rating = models.FloatField(default=0)
    colors = models.JSONField(default=list)  # ["black", "white", "blue"]

    def __str__(self):
        return self.name




from django.contrib.auth.models import User

class Order(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
   
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        username = self.user.username if self.user else "Unknown User"
        return f"Order #{self.id} by {username}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.CharField(max_length=255)  # You can replace with ForeignKey to Product if you have a Product model
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} x {self.product} (${self.price})"
    

class Shoe(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="shoes/")
    is_trending = models.BooleanField(default=False)

    def __str__(self):
        return self.name
    


class UploadedImage(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="uploads/")

    def __str__(self):
        return self.title
# shoe/models.py
from django.db import models

class Banners(models.Model):
    image = models.ImageField(upload_to="contactbanner/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Banners {self.id}"
