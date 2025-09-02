from random import randint

from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.
class CustomUser(AbstractUser):
    phone = models.IntegerField(null=True)
    role = models.CharField(max_length=20)
    is_verified = models.BooleanField(default=False)
    otp = models.IntegerField(null=True)

    def generate_otp(self):
        otp=str(randint(1000,9999))+str(self.id)
        self.otp=otp
        self.save()