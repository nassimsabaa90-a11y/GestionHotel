from django.db import models
from django.contrib.auth.models import User

class Room(models.Model):
    ROOM_TYPES = (('SIMPLE', 'Simple'), ('DOUBLE', 'Double'), ('SUITE', 'Suite'))
    number = models.CharField(max_length=10, unique=True)
    room_type = models.CharField(max_length=10, choices=ROOM_TYPES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"Chambre {self.number} - {self.room_type}"

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE) # Pour la gestion utilisateur
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reser. de {self.customer_name} (Chambre {self.room.number})"