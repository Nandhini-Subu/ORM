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