from django.urls import path
from . import views

app_name="posts"

urlpatterns = [
    path('', views.Posts_list, name="list" ),
    path('new-post/', views.New_post, name="new-post" ),
    path('<slug:slug>', views.Post_page, name="page" ),

]