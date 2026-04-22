from django import forms
from .models import Event
class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title','description','image','location','date','time','category']
        widgets = {'date': forms.DateInput(attrs={'type':'date'}), 'time': forms.TimeInput(attrs={'type':'time'})}
from django.forms import inlineformset_factory
from .models import Event, TicketType

TicketFormSet = inlineformset_factory(
    Event, TicketType,
    fields=("name", "price", "total_seats", "remaining_seats"),
    extra=1,
    can_delete=False
)
