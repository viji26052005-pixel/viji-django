from rest_framework import serializers
from .models import *
from Inventory.serializers import Productserializers


class Customerserializers(serializers.ModelSerializer):
    class Meta:
        model =Customer
        fields= '__all__'



class OrderSerializer(serializers.ModelSerializer):

    customer_reference = serializers.PrimaryKeyRelatedField(
        queryset=Customer.objects.all()
    )

    product_reference = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        required=False,
        allow_null=True
    )

    customer_details = Customerserializers(
        source='customer_reference',
        read_only=True
    )

    product_details = Productserializers(
        source='product_reference',
        read_only=True
    )

    class Meta:
        model = order
        fields = '__all__'