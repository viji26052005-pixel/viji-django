from django.db import models


class Product(models.Model):
    productname = models.CharField(max_length=20, null=True)
    productcode = models.CharField(max_length=24, null=True)
    price = models.FloatField(default=0)
    gst = models.IntegerField(default=0)
    foodproduct = models.BooleanField(default=False)
    image=models.ImageField(null=True,upload_to='images/')

    def __str__(self):
        return str(self.productname) + " " + str(self.productcode)