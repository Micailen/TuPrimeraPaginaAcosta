from django.db import models


from django.utils.text import slugify

class Post(models.Model):
    titulo = models.CharField(max_length=100)
    subtitulo = models.CharField(max_length=150)
    texto = models.TextField(blank=True, null=True)
    imagen = models.ImageField(upload_to='posts/', blank=True, null=True)
    fecha = models.DateField(auto_now_add=True)
    code = models.SlugField(unique=True, max_length=120, blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = slugify(self.titulo)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titulo
