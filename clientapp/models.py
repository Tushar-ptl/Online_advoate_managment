from django.db import models

# Create your models here.
class signup(models.Model):
    name=models.CharField(max_length=30)
    email=models.EmailField()
    country=models.CharField(max_length=30)
    password=models.CharField(max_length=30)
    img=models.ImageField(upload_to='image/')
    phone=models.CharField(max_length=10)
    lawyer=models.CharField(max_length=30)

class upload_document(models.Model):
    client_name = models.CharField(max_length=100)
    document_file = models.FileField(upload_to='images/')
    upload_date = models.DateTimeField(auto_now_add=True)
    lawyer_name=models.CharField(max_length=100)