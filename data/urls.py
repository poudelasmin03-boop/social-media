from django.urls import path
from .views import home_views,login_views,register_views,logout_views,profile_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
   path('',home_views,name="home"),
   path('register',register_views,name="register"),
   path('login',login_views,name="login"),
   path('logout',logout_views,name="logout"),
   path('profile',profile_views,name="profile")

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)