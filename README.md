# Ex02 Django ORM Web Application
# Date:
# AIM
To develop a Django application to store and retrieve data from a bank loan database using Object Relational Mapping(ORM).

# DESIGN STEPS
## STEP 1:
Clone the problem from GitHub

## STEP 2:
Create a new app in Django project

## STEP 3:
Enter the code for admin.py and models.py

## STEP 4:
Execute Django admin and create details for 10 cars

# PROGRAM
```
admin.py

from django.contrib import admin
from .models import Order

class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'customer_name',
        'customer_phone',
        'restaurant_name',
        'food_item',
        'quantity',
        'total_amount',
        'order_status',
    )

admin.site.register(Order, OrderAdmin)

models.py

from django.db import models

class Order(models.Model):

    customer_name = models.CharField(max_length=100)

    customer_phone = models.CharField(max_length=15)

    restaurant_name = models.CharField(max_length=100)

    food_item = models.CharField(max_length=100)

    quantity = models.IntegerField()

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    order_status = models.CharField(max_length=50)

    def __str__(self):
        return self.customer_name
urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
]
```

# OUTPUT

<img width="1898" height="967" alt="Screenshot 2026-11-21 195613" src="https://github.com/user-attachments/assets/82694bb9-067f-4739-ac09-68aaf2609c68" />

<img width="1522" height="371" alt="image" src="https://github.com/user-attachments/assets/7ca1cec0-b8cf-419f-a1f6-9c85db3ed1cd" />


# RESULT
Thus the program for creating a database using ORM hass been executed successfully
