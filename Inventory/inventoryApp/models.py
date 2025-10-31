from django.db import models
from django.contrib.auth.models import User


class InventoryItem(models.Model):
    name = models.ForeignKey('Products', on_delete=models.CASCADE, blank=False, null=False)
    quantity = models.PositiveIntegerField()
    category = models.ForeignKey('Category', on_delete=models.CASCADE, blank=True)
    price = models.DecimalField(max_digits=15, decimal_places=2, blank=False, default=100)
    date_created = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        ordering = ['id']

    def __Str__(self):
        return self.name



class Products(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = "Products"
        ordering = ['id']

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=200)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['id']

    def __str__(self):
        return self.name


class Profile(models.Model):
    email = models.EmailField(null=True, blank=True)
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    age = models.IntegerField()
    phone_number = models.CharField(max_length=11)
    address = models.CharField(max_length=200)
    city = models.CharField(max_length=199)
    active = models.BooleanField(default=True)

    objects = models.Manager()

    class Meta:
        ordering = ['id']


class SoldOutItems(models.Model):
    item = models.ForeignKey(InventoryItem, on_delete=models.CASCADE)
    quantity_sold = models.PositiveIntegerField()
    date_sold = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['id']
        verbose_name_plural = "Sold out items"


class Sale(models.Model):
    item = models.ForeignKey(InventoryItem, on_delete=models.CASCADE)
    unit_sold = models.PositiveIntegerField()
    buyer = models.ForeignKey(User, on_delete=models.CASCADE)
    sales_amount = models.DecimalField(max_digits=65, decimal_places=2)
    sales_date = models.DateField(auto_now_add=True)
    sales_number = models.IntegerField()

    class Meta:
        ordering = ['id']
