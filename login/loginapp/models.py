from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Profile(models.Model):
    user= models.OneToOneField(User, on_delete= models.CASCADE)
    phone = models.CharField(max_length=25)
    image = models.ImageField(upload_to='profile_images/', blank=True, null=True)
    address = models.TextField()
    date_of_birth = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        # return self.user
        return self.user.first_name + ' ' + self.user.last_name 
  
class TaskCategory(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name  
  
class Task(models.Model):
    user = models.ForeignKey(User, on_delete= models.CASCADE)
    title = models.CharField(max_length=100)
    discription = models.TextField()
    completed = models.BooleanField(default=False)
    due_date = models.DateTimeField()
    category = models.ForeignKey(TaskCategory, on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return self.title