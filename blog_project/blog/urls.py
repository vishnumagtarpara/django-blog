from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('create/', views.create_post),
    path('comment/<int:id>/', views.add_comment),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('signup/', views.signup, name='signup'),
]