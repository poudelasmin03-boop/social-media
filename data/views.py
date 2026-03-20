from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from .models import Profile,Post,myprofile
# Create your views here.
def home_views(request):
  if request.user.is_authenticated:
    profile, created = myprofile.objects.get_or_create(user=request.user)

  else:
    profile=None
    
  posts=Profile.objects.all()
  userposts=Post.objects.all()
 
  return render(request,'home.html',{'posts':posts,'userposts':userposts,'profile':profile})

def login_views(request):
   if request.method=="POST":
    username=request.POST.get('username')
    password=request.POST.get('password')
    
    user=authenticate(request,username=username,password=password)
    
    if user is not None:
      login(request,user)
      if user.is_superuser:
       return redirect('/admin/')
      elif user.is_staff:
        return redirect('home')
      else:
        return redirect('home')
    
    return render(request,'login.html',{'error':'Invalid username or password'})
   return render(request,'login.html')


def logout_views(request):
  logout(request)
  return  redirect('home')
def register_views(request):
  if request.method=="POST":
    username=request.POST.get('username')
    email=request.POST.get('email')
    password=request.POST.get('password')
    confirm_password=request.POST.get('password2')
    
    if password!=confirm_password:
      return render(request,'register.html',{'username':username,
                                         'email':email,
                                         'password':password,
                                         'confirn_password':confirm_password
                                         })
    if len(password)<8:
      return render(request,'register.html',{'error':'Password must have 8 character'})  
    
    User.objects.filter(username=username).first()
    
    if  User.objects.filter(username=username).first():
      return render(request,'register.html',{'error':'Username is already exits'})
    
    if User.objects.filter(email=email).first():
        return render(request,'register.html',{'error':'Username is already exits'})
      
    user=User.objects.create_user(username=username,email=email,password=password)  
    
    return render(request,'home.html',{"success":user.username}) 
     
  return render(request,'register.html')

@login_required(login_url='login')
def profile_views(request):
    profile, created = myprofile.objects.get_or_create(user=request.user)

    
    userposts = Post.objects.filter(user=request.user)

    if request.method == "POST":
        p_images = request.FILES.get('images')
        if p_images:
            profile.p_images = p_images 
            profile.save()
            return redirect('profile')  # redirect to refresh the page


    return render(request, 'profile.html', {
        'profile': profile,
        'userposts': userposts
    })