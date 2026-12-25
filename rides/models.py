from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    phone = models.CharField(max_length=15, blank=True)
    hostel = models.CharField(max_length=50, blank=True)
    joining_year = models.PositiveIntegerField(null=True, blank=True)

class Destination(models.Model):
    name = models.CharField(max_length=100, unique=True)


class Cab(models.Model):
    driver_name = models.CharField(max_length=100)
    destination = models.ForeignKey(Destination, on_delete=models.PROTECT)
    date = models.DateField(validators=[MinValueValidator(timezone.localdate)])
    time_slot = models.CharField(max_length=20)
    seats = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(4)])
    fare = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])
    dispatched = models.BooleanField(default=False)

class RideRequest(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    destination = models.ForeignKey(Destination, on_delete=models.PROTECT)
    date = models.DateField(validators=[MinValueValidator(timezone.localdate)])
    time_slot = models.CharField(max_length=20)
    status =  models.CharField(max_length=20, default="waiting")
    request_time = models.DateTimeField(auto_now_add=True)
    cab = models.ForeignKey(Cab, on_delete=models.PROTECT, null=True, blank=True)
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'destination', 'date', 'time_slot'],
                condition=models.Q(status='waiting'),
                name="one_waiting_request_per_trip",
            ),
        ]

