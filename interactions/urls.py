from django.urls import path
from . import views
urlpatterns = [
    path('like/<int:pk>/', views.toggle_like, name='toggle_like'),
    path('comment/<int:pk>/', views.add_comment, name='add_comment'),
]
