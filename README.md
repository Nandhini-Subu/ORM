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

home.html

<!DOCTYPE html>
<html>
<head>
    <title>Zomato Food Orders</title>

    <style>
        body {
            background-color: #fff0f0;
            font-family: Arial;
            text-align: center;
        }

        h1 {
            color: #e23744;
        }

        table {
            margin: auto;
            border-collapse: collapse;
            width: 90%;
            background-color: white;
        }

        th, td {
            border: 1px solid #e23744;
            padding: 12px;
        }

        th {
            background-color: #e23744;
            color: white;
        }
    </style>
</head>

<body>

    <h1>Zomato Food Order Management</h1>

    <h2>Customer Order Details</h2>

    <table>

        <tr>
            <th>Customer Name</th>
            <th>Phone</th>
            <th>Restaurant</th>
            <th>Food Item</th>
            <th>Quantity</th>
            <th>Total Amount</th>
            <th>Order Status</th>
        </tr>

        {% for order in orders %}

        <tr>
            <td>{{ order.customer_name }}</td>
            <td>{{ order.customer_phone }}</td>
            <td>{{ order.restaurant_name }}</td>
            <td>{{ order.food_item }}</td>
            <td>{{ order.quantity }}</td>
            <td>{{ order.total_amount }}</td>
            <td>{{ order.order_status }}</td>
        </tr>

        {% empty %}

        <tr>
            <td colspan="7">No orders available</td>
        </tr>

        {% endfor %}

    </table>

</body>
</html>

```


# OUTPUT

<img width="1915" height="977" alt="image" src="https://github.com/user-attachments/assets/ff890c2c-5f92-44d6-9304-d0e7449c7c2d" />

<img width="1522" height="371" alt="image" src="https://github.com/user-attachments/assets/7ca1cec0-b8cf-419f-a1f6-9c85db3ed1cd" />


# RESULT
Thus the program for creating a database using ORM hass been executed successfully
