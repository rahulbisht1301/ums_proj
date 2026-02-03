from django.db import models
class userinfo(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    mobile_number=models.CharField(max_length=15)
    registration_number=models.CharField(max_length=50,unique=True)
    
    
    
    def __str__(self):
        return f"{self.name} ({self.registration_number})"
# Create your models here.
