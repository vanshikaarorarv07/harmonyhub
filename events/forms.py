from django import forms
from .models import Event, Artist, Attendee, Ticket, Merchandise


class DateInput(forms.DateInput):
    input_type = 'date'


class TimeInput(forms.TimeInput):
    input_type = 'time'


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['event_name', 'venue', 'date', 'total_capacity', 'ticket_price']
        widgets = {
            'date': DateInput(),
        }


class ArtistForm(forms.ModelForm):
    class Meta:
        model = Artist
        fields = ['artist_name', 'genre', 'performance_time', 'price', 'event']
        widgets = {
            'performance_time': TimeInput(),
        }


class AttendeeForm(forms.ModelForm):
    class Meta:
        model = Attendee
        fields = ['attendee_name', 'email', 'age', 'gender', 'city']


class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['event', 'attendee']


class MerchandiseForm(forms.ModelForm):
    class Meta:
        model = Merchandise
        fields = ['item_name', 'price', 'quantity_sold', 'event']
