

from django.db import models

# Create your models here.
class Destination(models.Model):
    Place_name=models.CharField(max_length=200)
    Weather=models.CharField(max_length=50)
    Location=models.CharField(max_length=200)
    Link=models.URLField()
    Destination_img=models.ImageField(upload_to='destination')
    Description=models.TextField(max_length=1000)
    

