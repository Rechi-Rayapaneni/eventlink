from django.shortcuts import redirect, get_object_or_404
from .models import Like, Comment
from django.contrib.auth.decorators import login_required
from .forms import CommentForm
from events.models import Event
def toggle_like(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if not request.user.is_authenticated:
        return redirect('login')
    obj, created = Like.objects.get_or_create(user=request.user, event=event)
    if not created:
        obj.delete()
    return redirect('event_detail', pk=pk)
@login_required
def add_comment(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            c = form.save(commit=False)
            c.user = request.user
            c.event = event
            c.save()
    return redirect('event_detail', pk=pk)
