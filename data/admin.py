from django.contrib import admin
from .models import Profile
# Register your models here.


@admin.register(Profile)

class UploadAdmin(admin.ModelAdmin):
  list_display=(("title"),("images"),"video")
