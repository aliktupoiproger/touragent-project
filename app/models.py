from django.db import models


class place(models.Model):
    title = models.CharField(max_length=255)
    cover = models.ImageField()


class Tour(models.Model):
    start = models.DateTimeField(auto_now_add=True)
    end = models.DateTimeField()

    adult_count = models.IntegerField()
    children_count = models.IntegerField()
    room_count = models.IntegerField()

    price = models.IntegerField()
    cover = models.ImageField()

    title = models.CharField(max_length=255,blank=True)
    descrip = models.CharField(max_length=1000,blank=True)
class rev(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(max_length=255)
    subject = models.CharField(max_length=255)
    msg = models.CharField(max_length=50000)
    
    

