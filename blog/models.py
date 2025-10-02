from django.db import models

# Create your models here.
class Carusel(models.Model):
    name = models.CharField(max_length=100)
    bio =models.TextField()
    img = models.ImageField(upload_to='Carusel/')

    def __str__(self):
        return self.name


class Computer(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    img = models.ImageField(upload_to='Computer/')
    def __str__(self):
        return self.name










class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name




class Product(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='Product/')
    Samsung = models.CharField(max_length=100)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    chegirmadan_keyingi_narx = models.DecimalField(decimal_places=2, max_digits=10)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    def __str__(self):
        return self.name
