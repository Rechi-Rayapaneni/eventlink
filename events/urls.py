from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('event/<int:pk>/', views.event_detail, name='event_detail'),

    # RSVP
    path('event/<int:pk>/rsvp/<str:status>/', views.rsvp, name='rsvp'),

    # Like + Comment
    path('event/<int:pk>/like/', views.like_event, name='like_event'),
    path('event/<int:pk>/comment/', views.add_comment, name='add_comment'),

    # Events
    path('add/', views.add_event, name='add_event'),
    path('activity/', views.my_activity, name='my_activity'),

    # Ticket Booking
    path("event/<int:event_id>/ticket/<int:ticket_id>/book/", views.book_ticket, name="book_ticket"),
]

