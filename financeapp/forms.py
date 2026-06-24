from django import forms
from .models import Customer, Loan, Payment


class CustomerForm(forms.ModelForm):

    class Meta:
        model = Customer

        fields = [
            'name',
            'phone',
            'address',
            'aadhar'
        ]

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control'}),
            'aadhar': forms.TextInput(attrs={'class': 'form-control'}),
        }


class LoanForm(forms.ModelForm):

    class Meta:
        model = Loan

        fields = [
            'customer',
            'principal_amount',
            'interest_rate',
            'start_date',
            'due_date',
            'duration_months',
            'status'
        ]

        widgets = {
            'customer': forms.Select(attrs={'class': 'form-control'}),
            'principal_amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'interest_rate': forms.NumberInput(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'due_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'duration_months': forms.NumberInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }


class PaymentForm(forms.ModelForm):

    class Meta:
        model = Payment

        fields = [
            'loan',
            'amount_paid',
            'payment_date',
            'notes'
        ]

        widgets = {
            'loan': forms.Select(attrs={'class': 'form-control'}),
            'amount_paid': forms.NumberInput(attrs={'class': 'form-control'}),
            'payment_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'notes': forms.Textarea(attrs={'class': 'form-control'}),
        }