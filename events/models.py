from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class Event(models.Model):
    event_name = models.CharField(max_length=200)
    venue = models.CharField(max_length=200)
    date = models.DateField()
    total_capacity = models.PositiveIntegerField()
    tickets_sold = models.PositiveIntegerField(default=0)
    ticket_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def __str__(self):
        return self.event_name

    @property
    def tickets_available(self):
        return max(self.total_capacity - self.tickets_sold, 0)


class Attendee(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    attendee_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.attendee_name


class Artist(models.Model):
    artist_name = models.CharField(max_length=150)
    genre = models.CharField(max_length=100)
    performance_time = models.TimeField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='artists')

    def __str__(self):
        return self.artist_name


class Ticket(models.Model):
    ticket_id = models.AutoField(primary_key=True)
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='tickets')
    attendee = models.ForeignKey(Attendee, on_delete=models.CASCADE, related_name='tickets')
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    purchase_date = models.DateField(default=timezone.now)

    def clean(self):
        if self.event and self.event.tickets_sold >= self.event.total_capacity:
            raise ValidationError('Cannot book ticket. Venue capacity reached.')

    def save(self, *args, **kwargs):
        is_new = self._state.adding
        self.full_clean()
        if self.event:
            self.price = self.event.ticket_price
        super().save(*args, **kwargs)
        if is_new and self.event:
            self.event.tickets_sold += 1
            self.event.save(update_fields=['tickets_sold'])

    def __str__(self):
        return f"Ticket {self.ticket_id}"


class Merchandise(models.Model):
    item_name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity_sold = models.PositiveIntegerField(default=0)
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='merchandise')

    def __str__(self):
        return self.item_name
