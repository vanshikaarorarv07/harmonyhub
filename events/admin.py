from django.contrib import admin
from .models import Event, Artist, Ticket, Attendee, Merchandise


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('event_name', 'venue', 'date', 'total_capacity', 'tickets_sold', 'tickets_available', 'ticket_price')
    search_fields = ('event_name', 'venue')


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ('artist_name', 'genre', 'performance_time', 'price', 'event')
    list_filter = ('genre', 'event')
    search_fields = ('artist_name',)


@admin.register(Attendee)
class AttendeeAdmin(admin.ModelAdmin):
    list_display = ('attendee_name', 'email', 'age', 'gender', 'city')
    list_filter = ('gender', 'city')
    search_fields = ('attendee_name', 'email')


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('ticket_id', 'event', 'attendee', 'price', 'purchase_date')
    list_filter = ('event', 'purchase_date')
    search_fields = ('attendee__attendee_name',)
    readonly_fields = ('ticket_id', 'price', 'purchase_date')


@admin.register(Merchandise)
class MerchandiseAdmin(admin.ModelAdmin):
    list_display = ('item_name', 'event', 'price', 'quantity_sold')
    list_filter = ('event',)
    search_fields = ('item_name',)
