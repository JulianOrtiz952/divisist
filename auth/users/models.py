from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

class User(AbstractUser):
   
    email = models.EmailField(_("email address"), unique=True)

    
    document_id = models.CharField(max_length=30, blank=True)
    full_name   = models.CharField(max_length=150, blank=True)
    career      = models.CharField(max_length=120, blank=True)  
    semester    = models.PositiveSmallIntegerField(default=1)

    # Hacemos que el login sea por email
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]  # para createsuperuser

    def __str__(self):
        return self.email
