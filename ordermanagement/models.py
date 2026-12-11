from django.db import models
from Inventory.models import Product


class Customer(models.Model):

    customer_name = models.CharField(max_length=100)
    orderyear = models.IntegerField()

    def __str__(self):
        return self.customer_name


class order(models.Model):

    customer_reference = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE
    )

    product_reference = models.ForeignKey(
        Product,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    order_number = models.FloatField(default=0)
    order_date = models.DateField(null=True, blank=True)
    quantity = models.IntegerField(default=0)

    amount = models.FloatField(default=0)
    gstamount = models.FloatField(default=0)
    billamount = models.FloatField(default=0)

    orderstatus = models.CharField(max_length=20, default='pending')

    def save(self, *args, **kwargs):

        print("SAVE METHOD CALLED")

        if self.product_reference:

            price = self.product_reference.price
            gst = self.product_reference.gst

            self.amount = price * self.quantity

            self.gstamount = self.amount * gst / 100

            self.billamount = self.amount + self.gstamount

        else:
            self.amount = 0
            self.gstamount = 0
            self.billamount = 0

        super().save(*args, **kwargs)