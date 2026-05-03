from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, F, DecimalField, ExpressionWrapper
from django.shortcuts import render, redirect
from .models import Event, Artist, Attendee, Ticket, Merchandise
from .forms import EventForm, ArtistForm, AttendeeForm, TicketForm, MerchandiseForm




def cover_page(request):
    return render(request, 'events/cover.html')
@login_required
def dashboard(request):
    total_events = Event.objects.count()
    total_artists = Artist.objects.count()
    total_attendees = Attendee.objects.count()
    total_tickets = Ticket.objects.count()
    total_merch_items = Merchandise.objects.count()

    ticket_revenue = Ticket.objects.aggregate(total=Sum('price'))['total'] or 0
    merch_revenue_expr = ExpressionWrapper(
        F('price') * F('quantity_sold'),
        output_field=DecimalField(max_digits=12, decimal_places=2),
    )
    merch_revenue = Merchandise.objects.aggregate(total=Sum(merch_revenue_expr))['total'] or 0

    recent_events = Event.objects.order_by('date')[:5]

    context = {
        'total_events': total_events,
        'total_artists': total_artists,
        'total_attendees': total_attendees,
        'total_tickets': total_tickets,
        'total_merch_items': total_merch_items,
        'ticket_revenue': ticket_revenue,
        'merch_revenue': merch_revenue,
        'recent_events': recent_events,
    }
    return render(request, 'events/dashboard.html', context)


@login_required
def event_list(request):
    events = Event.objects.all().order_by('date')
    return render(request, 'events/event_list.html', {'events': events})


@login_required
def add_event(request):
    form = EventForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Event added successfully.')
        return redirect('event_list')
    return render(request, 'events/form.html', {'form': form, 'title': 'Add Event'})


@login_required
def artist_list(request):
    artists = Artist.objects.select_related('event').all().order_by('performance_time')
    return render(request, 'events/artist_list.html', {'artists': artists})


@login_required
def add_artist(request):
    form = ArtistForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Artist added successfully.')
        return redirect('artist_list')
    return render(request, 'events/form.html', {'form': form, 'title': 'Add Artist'})


@login_required
def attendee_list(request):
    attendees = Attendee.objects.all().order_by('attendee_name')
    return render(request, 'events/attendee_list.html', {'attendees': attendees})


@login_required
def add_attendee(request):
    form = AttendeeForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Attendee added successfully.')
        return redirect('attendee_list')
    return render(request, 'events/form.html', {'form': form, 'title': 'Add Attendee'})


@login_required
def ticket_list(request):
    tickets = Ticket.objects.select_related('event', 'attendee').all().order_by('-purchase_date', '-ticket_id')
    return render(request, 'events/ticket_list.html', {'tickets': tickets})


@login_required
def add_ticket(request):
    form = TicketForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Ticket booked successfully.')
                return redirect('ticket_list')
            except Exception as e:
                messages.error(request, str(e))
        else:
            messages.error(request, 'Please correct the errors below.')
    return render(request, 'events/form.html', {'form': form, 'title': 'Book Ticket'})


@login_required
def merchandise_list(request):
    items = Merchandise.objects.select_related('event').all().order_by('item_name')
    return render(request, 'events/merchandise_list.html', {'items': items})


@login_required
def add_merchandise(request):
    form = MerchandiseForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Merchandise added successfully.')
        return redirect('merchandise_list')
    return render(request, 'events/form.html', {'form': form, 'title': 'Add Merchandise'})


@login_required
def reports(request):
    event_summary = Event.objects.annotate(
        revenue=Sum('tickets__price'),
        attendees_count=Count('tickets'),
    ).order_by('date')

    gender_report = Attendee.objects.values('gender').annotate(total=Count('id')).order_by('gender')
    city_report = Attendee.objects.values('city').annotate(total=Count('id')).order_by('-total')

    merch_sales = Merchandise.objects.annotate(
        total_sales=ExpressionWrapper(
            F('price') * F('quantity_sold'),
            output_field=DecimalField(max_digits=12, decimal_places=2),
        )
    ).order_by('-total_sales')

    return render(
        request,
        'events/reports.html',
        {
            'event_summary': event_summary,
            'gender_report': gender_report,
            'city_report': city_report,
            'merch_sales': merch_sales,
        },
    )
