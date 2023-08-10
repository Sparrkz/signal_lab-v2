from django.contrib.auth.models import User
from django.db import models

# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, default=1)
    # username = models.CharField(max_length=255, unique=True, default='')
    mobile_number = models.CharField(max_length=20, default='', blank=True, null=True)
    country = models.CharField(max_length=255, blank=True, null=True)
    total_balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    total_deposits = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    package = models.CharField( max_length=255,blank=True, null=True)

    
    def __str__(self):
        return self.user.username
    
    def get_total_transactions(self):
        return self.total_deposits + self.total_balance