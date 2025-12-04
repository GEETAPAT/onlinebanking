from django.db import models
from django.contrib.auth.models import User
from decimal import Decimal

class BankAccount(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def deposit(self, amount):
        if amount > 0:
            self.balance += Decimal(amount)
            self.save()
        else:
            raise ValueError("Deposit amount must be positive")

    def withdraw(self, amount):
        if amount > 0:
            if self.balance >= Decimal(amount):
                self.balance -= Decimal(amount)
                self.save()
            else:
                raise ValueError("Insufficient balance")
        else:
            raise ValueError("Withdrawal amount must be positive")

    def __str__(self):
        return f"{self.user.username} - Balance: ${self.balance}"
