from django.db import models
from django.contrib.auth.models import User


class Customer(models.Model):

    manager = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="customers"
    )

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    aadhar = models.CharField(max_length=20, unique=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Loan(models.Model):

    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Closed', 'Closed'),
        ('Overdue', 'Overdue'),
    )

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="loans"
    )

    principal_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    interest_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        help_text="Monthly interest percentage"
    )

    start_date = models.DateField()

    due_date = models.DateField()

    duration_months = models.PositiveIntegerField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Active"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def monthly_interest(self):
        return (
            self.principal_amount *
            self.interest_rate
        ) / 100

    def total_interest(self):
        return (
            self.principal_amount *
            self.interest_rate *
            self.duration_months
        ) / 100

    def total_payable(self):
        return (
            self.principal_amount +
            self.total_interest()
        )

    def total_paid(self):
        return sum(
            payment.amount_paid
            for payment in self.payments.all()
        )

    def remaining_balance(self):
        return (
            self.total_payable() -
            self.total_paid()
        )

    def __str__(self):
        return f"Loan #{self.id} - {self.customer.name}"


class Payment(models.Model):

    loan = models.ForeignKey(
        Loan,
        on_delete=models.CASCADE,
        related_name="payments"
    )

    amount_paid = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    payment_date = models.DateField()

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.loan.customer.name} - {self.amount_paid}"