from django.db import models
from django.contrib.auth.models import User
class UserProfile(models.Model):
    ROLE_CHOICES = (
        ('ATTENDEE', 'Attendee'),
        ('ORGANIZER', 'Organizer'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='ATTENDEE')
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=255, blank=True)
    profile_pic = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return self.user.username
