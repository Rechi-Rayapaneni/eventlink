from django.shortcuts import render, redirect, get_object_or_404
from .models import Event, EventInterest
from .forms import EventForm
from django.contrib.auth.decorators import login_required
from interactions.models import Like, Comment
from django.db.models import Count
from django.core.paginator import Paginator
from users.models import UserProfile
from .forms import EventForm, TicketFormSet
from .models import Event, EventInterest, TicketType, TicketPurchase

def home(request):
    event_list = Event.objects.all().order_by('created_at')

    paginator = Paginator(event_list, 6)  # show 6 events per page
    page_number = request.GET.get('page')
    events = paginator.get_page(page_number)

    return render(request, 'events/home.html', {'events': events})

def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)

    # SAFE PROFILE ACCESS
    profile = getattr(request.user, "userprofile", None) if request.user.is_authenticated else None

    # User RSVP
    user_rsvp = None
    if request.user.is_authenticated:
        user_rsvp = EventInterest.objects.filter(user=request.user, event=event).first()

    # Counts
    going_count = EventInterest.objects.filter(event=event, status='GOING').count()
    interested_count = EventInterest.objects.filter(event=event, status='INTERESTED').count()

    # Likes & Comments
    likes = Like.objects.filter(event=event).count()
    comments = Comment.objects.filter(event=event).order_by('-timestamp')

    return render(request, 'events/detail.html', {
        'event': event,
        'user_rsvp': user_rsvp,
        'profile': profile,
        'going_count': going_count,
        'interested_count': interested_count,
        'likes': likes,
        'comments': comments,
    })

@login_required
def add_event(request):
    # SAFE PROFILE ACCESS
    profile = getattr(request.user, "profile", None) or getattr(request.user, "userprofile", None)

    if profile is None:
        profile = UserProfile.objects.create(user=request.user)

    # Only organizers can add events
    if profile.role != "ORGANIZER":
        return HttpResponse("Only organizers can add events.")

    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            ev = form.save(commit=False)
            ev.organizer = request.user
            ev.save()
            return redirect('home')
    else:
        form = EventForm()

    return render(request, 'events/add_event.html', {'form': form})

from django.http import HttpResponse
@login_required
def rsvp(request, pk, status):
    event = get_object_or_404(Event, pk=pk)

    # Correct way to access profile
    profile = getattr(request.user, "userprofile", None)
    if profile is None:  
        profile = UserProfile.objects.create(user=request.user)

    # Only attendees can RSVP
    if profile.role != "ATTENDEE":
        return HttpResponse("Only attendees can RSVP.")

    # Create or update RSVP record
    interest, created = EventInterest.objects.get_or_create(
        user=request.user,
        event=event,
        defaults={'status': status}
    )

    if not created:
        interest.status = status
        interest.save()

    return redirect("event_detail", pk=pk)
from django.contrib.auth.decorators import login_required
from .models import EventInterest

@login_required
def interested_events(request):
    interests = EventInterest.objects.filter(
        user=request.user,
        status='INTERESTED'
    ).select_related('event').order_by('-timestamp')

    events = [i.event for i in interests]

    return render(request, 'events/interested_events.html', {'events': events})
from interactions.models import Like, Comment

@login_required
def my_activity(request):
    created_events = Event.objects.filter(organizer=request.user).order_by('-created_at')

    going_events = EventInterest.objects.filter(
        user=request.user,
        status='GOING'
    ).select_related('event').order_by('-timestamp')

    interested_events = EventInterest.objects.filter(
        user=request.user,
        status='INTERESTED'
    ).select_related('event').order_by('-timestamp')

    liked_events = Like.objects.filter(
        user=request.user
    ).select_related('event').order_by('-timestamp')

    comments = Comment.objects.filter(
        user=request.user
    ).select_related('event').order_by('-timestamp')

    return render(request, 'events/my_activity.html', {
        'created_events': created_events,
        'going_events': going_events,
        'interested_events': interested_events,
        'liked_events': liked_events,
        'comments': comments,
    })

@login_required
def like_event(request, pk):
    event = get_object_or_404(Event, pk=pk)

    existing_like = Like.objects.filter(user=request.user, event=event).first()

    if existing_like:
        existing_like.delete()  # Unlike
    else:
        Like.objects.create(user=request.user, event=event)

    return redirect('event_detail', pk=pk)


@login_required
def add_comment(request, pk):
    event = get_object_or_404(Event, pk=pk)

    text = request.POST.get("comment_text")
    if text:
        Comment.objects.create(user=request.user, event=event, text=text)

    return redirect('event_detail', pk=pk)

from django.http import HttpResponse
from .models import TicketType, TicketPurchase

@login_required
def book_ticket(request, event_id, ticket_id):
    profile = getattr(request.user, "profile", None) or getattr(request.user, "userprofile", None)

    if profile.role != "ATTENDEE":
        return HttpResponse("Only attendees can book tickets.")

    ticket = get_object_or_404(TicketType, pk=ticket_id, event_id=event_id)

    if ticket.remaining_seats <= 0:
        return HttpResponse("No seats left.")

    # Create ticket purchase
    TicketPurchase.objects.create(
        user=request.user,
        ticket=ticket
    )

    # Reduce seat countferred
    ticket.remaining_seats -= 1
    ticket.save()

    return redirect('event_detail', pk=event_id)
# user preference management login_required
# youre developing a fitness tracking application that allows users to customise their workoout routines.
# implement cookie management in django to store user preferences,such as workout intensity or prerred exercises.ensure that cookies are securely managed and expire after a set period
# your website requires user authentication for accessing certain features.desing a login page where users can enter their credentials.implement a remember me functionality using cookies,allowing users to stay logged in across browser sessions for conviniencd
# Login page: check/uncheck Remember Me:

# If checked, session persists for 30 days (set in login_view).

# If unchecked, session expires when the browser closes (session expiry 0).