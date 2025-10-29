from django.contrib import admin
from django.db import models
import os
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import post_delete

# Create your models here.
class CustomItem(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="CI/")
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    def delete(self, *args, **kwargs):
        if self.image: 
            if os.path.isfile(self.image.path):
                os.remove(self.image.path) 
        super().delete(*args, **kwargs)
    
class Perks(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='perks/')
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    def delete(self, *args, **kwargs):
        if self.image: 
            if os.path.isfile(self.image.path):
                os.remove(self.image.path) 
        super().delete(*args, **kwargs)

@receiver(post_delete, sender=CustomItem)
def delete_customitem_image(sender, instance, **kwargs):
    if instance.image and os.path.isfile(instance.image.path):
        os.remove(instance.image.path)

class CustomRole(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="CR/")
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    def delete(self, *args, **kwargs):
        if self.image: 
            if os.path.isfile(self.image.path):
                os.remove(self.image.path) 
        super().delete(*args, **kwargs)

class Attendance(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=[('IN', 'In'), ('OUT', 'Out')], default='OUT')

    def __str__(self):
        return f'{self.user.username} - {self.status}'
    


class Ticket(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=255)
    message = models.TextField()  # ← 이 줄을 추가
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ticket from {self.user} - {self.subject}"

    class Meta:
        ordering = ("created_at",)

class Message(models.Model):
    ticket = models.ForeignKey(Ticket, related_name='messages', on_delete=models.CASCADE)
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("created_at",)