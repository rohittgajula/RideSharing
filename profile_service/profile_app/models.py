import uuid
from django.db import models

# -------------------------------
# Profile Model
# -------------------------------
class Profile(models.Model):
    id = models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True)
    user_id = models.UUIDField(unique=True)  # comes from auth_service
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    photo = models.URLField(blank=True, null=True)
    role = models.CharField(max_length=10, choices=(("rider", "Rider"), ("driver", "Driver")))
    rating = models.FloatField(default=0.0)
    total_rides = models.IntegerField(default=0)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} ({self.role})"


# -------------------------------
# Vehicle Model (for Drivers)
# -------------------------------
class Vehicle(models.Model):
    id = models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True)
    driver = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="vehicles")
    model = models.CharField(max_length=100)
    plate_number = models.CharField(max_length=20, unique=True)
    color = models.CharField(max_length=30)
    capacity = models.IntegerField(default=4)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.model} ({self.plate_number})"


# -------------------------------
# Rating Model
# -------------------------------
class Rating(models.Model):
    id = models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True)
    ride_id = models.UUIDField()  # from ride_service
    driver = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="received_ratings")
    rider = models.UUIDField()  # rider_id from auth_service
    rating = models.FloatField()
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Rating {self.rating} for {self.driver}"


# -------------------------------
# Payment Method (Optional)
# -------------------------------
class PaymentMethod(models.Model):
    id = models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True)
    user = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="payment_methods")
    method_type = models.CharField(
        max_length=20, choices=(("card", "Card"), ("cash", "Cash"), ("wallet", "Wallet"))
    )
    card_number = models.CharField(max_length=16, blank=True, null=True)
    expiry_date = models.CharField(max_length=5, blank=True, null=True)
    provider = models.CharField(max_length=50, blank=True, null=True)
    is_default = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.method_type} ({self.user.first_name})"
