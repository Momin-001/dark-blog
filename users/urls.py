from django.urls import path
from . import views

app_name="users"

urlpatterns = [
    path('register/', views.Users_register, name="register" ),
    path('login/', views.Users_login, name="login" ),
    path('logout/', views.Users_logout, name="logout" ),

]