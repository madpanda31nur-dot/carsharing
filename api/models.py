from django.db import models
from django.contrib.auth.models import User


class Car(models.Model):
    CATEGORY_CHOICES = [
        ("LUX", "LUX Class"),
        ("SPORT", "Sport Class"),
        ("PREMIUM", "Premium Class"),
        ("BUSINESS", "Business Class"),
        ("ECONOM", "Econom Class"),
    ]

    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to="cars/", blank=True, null=True)
    gallery = models.JSONField(default=list, blank=True, null=True)
    power = models.CharField(max_length=100, blank=True, null=True, default="")
    engine = models.CharField(max_length=100, blank=True, null=True, default="")
    acceleration = models.CharField(max_length=100, blank=True, null=True, default="")
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    country_flag = models.CharField(max_length=10, blank=True, null=True, default="🇰🇿")

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        blank=True,
        null=True,
        default="LUX"
    )

    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Booking(models.Model):
    STATUS_CHOICES = [
        ("active", "Active"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    total_price = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="active")

    def __str__(self):
        return f"{self.user.username} → {self.car.name} ({self.status})"
