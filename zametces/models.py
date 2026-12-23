from django.db import models
from django.contrib.auth.models import User


class Debtor(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='debtors')
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    srok = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    @property
    def balance(self):
        total = 0
        for operation in self.operations.all():
            if operation.type == 'plus':
                total += operation.amount
            else:
                total -= operation.amount
        return total


class Operation(models.Model):
    TYPES = (
        ('plus', 'Взял в долг'),
        ('minus', 'Вернул'),
    )
    debtor = models.ForeignKey(Debtor, on_delete=models.CASCADE, related_name='operations')
    type = models.CharField(max_length=5, choices=TYPES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    comment = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.debtor.name} - {self.type} - {self.amount}"
