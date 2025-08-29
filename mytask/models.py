from django.db import models
from datetime import datetime
from django.contrib.auth.models import User

# Create your models here.
# mytask_profile
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile", primary_key=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    picture = models.ImageField(upload_to="profile_pictures/", 
			    default="profile_pictures/default.png",
			    blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s profile"

# mytask_category
class Category(models.Model):
    name=models.CharField(max_length=50)
    hex_color=models.CharField(max_length=10)
    def __str__(self):
        return self.name
    
# mytask_tag
class Tag(models.Model):
    label = models.CharField(max_length=100)
    def __str__(self):
        return self.label
    
# mytask_task
class Task(models.Model):
    name=models.CharField(max_length=200)
    note=models.TextField(max_length=500)
    due_date=models.DateField(null=True,blank=True)
    create_at=models.DateTimeField(auto_now_add=True)
    category=models.ForeignKey(Category, on_delete=models.CASCADE, related_name='mytask')
    tag=models.ManyToManyField(Tag, related_name='mytask')
    
    def __str__(self):
        return self.name
    
class Note(models.Model):
    content=models.CharField(max_length=255)
    task=models.ForeignKey(Task, on_delete=models.CASCADE, related_name='mytask')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.content