from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Profile(models.Model):
  title=models.CharField(max_length=100)
  images=models.ImageField(upload_to='adminimages/',null=True,blank=True)
  video=models.FileField(upload_to='adminvideos/', null=True,blank=True)  
  
  def __str__(self):
    return self.title

class Post(models.Model):
  user=models.ForeignKey(User,on_delete=models.CASCADE)
  title=models.CharField(max_length=100)
  images=models.ImageField(upload_to='userimages/',null=True,blank=True)
  video=models.FileField(upload_to='uservideos/', null=True,blank=True)  
  
  def __str__(self):
     return self.user.username
   
   
   
class myprofile(models.Model):
   user=models.OneToOneField(User,on_delete=models.CASCADE) 
   p_images=models.ImageField(upload_to='profile_images',null=True,blank=True)
   
   
   def __str__(self):
      return self.user.username
   