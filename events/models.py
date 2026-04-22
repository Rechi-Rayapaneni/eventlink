from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Event(models.Model):
    organizer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='organized_events')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    location = models.CharField(max_length=255)
    date = models.DateField()
    time = models.TimeField()
    category = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    # ⭐ NEW METHOD FOR UPCOMING / COMPLETED TAG
    def is_completed(self):
        return self.date < timezone.now().date()


class EventInterest(models.Model):
    STATUS_CHOICES = (
        ('INTERESTED', 'Interested'),
        ('GOING', 'Going'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='interests')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'event')
class TicketType(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="tickets")
    name = models.CharField(max_length=100)  # Normal, VIP, Early Bird etc.
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    total_seats = models.IntegerField(default=0)
    remaining_seats = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} - {self.event.title}"
    
class TicketPurchase(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    ticket_type = models.ForeignKey(TicketType, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.ticket_type.name}"
