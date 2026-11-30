from django.db import models

# Create your models here.
class Product(models.Model):
    product_name=models.CharField(max_length=200)
    product_code=models.CharField(max_length=200,unique=True)
    category=models.CharField(max_length=200,null=True)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    stock_quantity=models.PositiveIntegerField()
    image=models.ImageField(upload_to="products",null=True)

