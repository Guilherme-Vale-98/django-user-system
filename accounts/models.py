from django.db import models

# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True, error_messages={
            'unique': "Email já cadastrado.", 
            'required': "Por favor, insira um email.",
            'invalid': "Insira um email válido."
        }) 

    def __str__(self):
        return f"{self.name} ({self.email})"