
from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('events/', views.event_list, name='event_list'),
    path('events/add/', views.add_event, name='add_event'),
    path('artists/', views.artist_list, name='artist_list'),
    path('artists/add/', views.add_artist, name='add_artist'),
    path('attendees/', views.attendee_list, name='attendee_list'),
    path('attendees/add/', views.add_attendee, name='add_attendee'),
    path('tickets/', views.ticket_list, name='ticket_list'),
    path('tickets/add/', views.add_ticket, name='add_ticket'),
    path('merchandise/', views.merchandise_list, name='merchandise_list'),
    path('merchandise/add/', views.add_merchandise, name='add_merchandise'),
    path('reports/', views.reports, name='reports'),
]
