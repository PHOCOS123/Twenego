from django.db import models

# Create your models here.
class User(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.email
    
class Products(models.Model):
    name = models.CharField(max_length = 100)
    price = models.DecimalField(decimal_places = 2 , max_digits =10)
    quantity = models.IntegerField()
    
    def __str__(self):
        return self.name
    
class Sales(models.Model):
    product = models.ForeignKey(Products,on_delete = models.CASCADE)
    quantity = models.IntegerField(default=1)
    total_price = models.DecimalField(max_digits = 10, decimal_places = 2)
    sale_date = models.DateTimeField(auto_now_add = True)
    
    def __str__(self):
        return f"{self.quantity} x {self.product.name} on {self.sale_date.strftime('%Y-%m-%d')}"
    

class Suppliers(models.Model):
    name = models.CharField(max_length =225)
    contact_person = models.CharField(max_length = 225, blank=True, null =True)
    email = models.EmailField(unique =True)
    phone_number = models.CharField(max_length = 20)
    address = models.TextField(blank =True,null =True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name