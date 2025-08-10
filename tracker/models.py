from django.contrib.auth.models import User
from django.db import models


class Tracker(models.Model):
    CATEGORY_CHOICES = [
        ('groceries', 'Groceries'),
        ('electricity', 'Electricity'),
        ('rent', 'Rent'),
        ('fastfood', 'Fast Food'),
        ('fuel', 'fuel'),
        ('shopping', 'Shopping'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    Name_tracker = models.CharField(max_length=100)
    date = models.DateField()
    Category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    amount = models.IntegerField()

    def __str__(self):
        return self.Name_tracker