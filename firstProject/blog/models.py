from django.db import models

# Create your models here.
class Blog(models.Model):
    name = models.CharField(max_length=50, verbose_name="Blog Name")
    roll = models.IntegerField(unique=True)
    age = models.IntegerField(null=True)
    father_name = models.CharField(max_length=50, blank=True, null=True)
    
    def __str__(self):
        return f"{self.name}, {self.roll}"