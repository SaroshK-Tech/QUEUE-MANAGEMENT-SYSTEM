from django.db import models

# Create your models here.
class counter(models.Model):
    CounterName=models.CharField(max_length=50)
    CounterHead=models.CharField(max_length=50)
    CounterHeadUrdu=models.CharField(max_length=100)
    ServingNumber=models.IntegerField()
    CounterRoom=models.CharField(max_length=50)
    def __str__(self):
        return self.CounterName

class News(models.Model):
    NewsText=models.CharField(max_length=1000)
    NewsUrdu=models.CharField(max_length=1000)
    NewsHead=models.CharField(max_length=50)
    
    def __str__(self):
        return self.NewsHead