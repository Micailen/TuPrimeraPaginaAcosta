from django.db import models
from django.contrib.auth.models import AbstractUser
import os
import uuid

def user_avatar_path(instance, filename):
    ext = filename.split('.')[-1]
    filename = f"{uuid.uuid4()}.{ext}"
    return os.path.join('avatars', filename)

class UsuarioPersonalizado(AbstractUser):
    avatar = models.ImageField(upload_to= user_avatar_path,
                               default= "avatars/default.png", 
                               blank=True, 
                               null=True,
    )
    bio = models.TextField(blank=True, null=True)   

    def __str__(self):
        return f"Usuario: {self.username}"

    class Meta:
        app_label = 'cuentas'