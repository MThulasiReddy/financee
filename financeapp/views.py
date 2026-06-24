from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import CustomerForm
from django.shortcuts import get_object_or_404

from .models import Customer, Loan, Payment


from .forms import LoanForm, PaymentForm
from django.db.models import Sum
from datetime import date


def login_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        messages.error(
            request,
            "Invalid Username or Password"
        )

    return render(
        request,
        'auth/login.html'
    )


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):

    total_customers = Customer.objects.count()

    total_loans = Loan.objects.count()

    total_amount = sum(
        loan.principal_amount
        for loan in Loan.objects.all()
    )

    total_paid = sum(
        payment.amount_paid
        for payment in Payment.objects.all()
    )

    outstanding_amount = total_amount - total_paid

    context = {
        'total_customers': total_customers,
        'total_loans': total_loans,
        'total_amount': total_amount,
        'outstanding_amount': outstanding_amount,
    }

    return render(
        request,
        'dashboard/dashboard.html',
        context
    )


@login_required
def customer_list(request):

    customers = Customer.objects.all()

    return render(
        request,
        'customers/customer_list.html',
        {'customers': customers}
    )



@login_required
def customer_create(request):

    if request.method == "POST":

        form = CustomerForm(request.POST)

        if form.is_valid():

            customer = form.save(commit=False)

            customer.manager = request.user

            customer.save()

            return redirect('customer_list')

    else:
        form = CustomerForm()

    return render(
        request,
        'customers/customer_create.html',
        {'form': form}
    )



@login_required
def customer_update(request, pk):

    customer = get_object_or_404(
        Customer,
        pk=pk
    )

    if request.method == "POST":

        form = CustomerForm(
            request.POST,
            instance=customer
        )

        if form.is_valid():
            form.save()
            return redirect('customer_list')

    else:
        form = CustomerForm(
            instance=customer
        )

    return render(
        request,
        'customers/customer_update.html',
        {
            'form': form,
            'customer': customer
        }
    )



@login_required
def customer_delete(request, pk):

    customer = get_object_or_404(
        Customer,
        pk=pk
    )

    if request.method == "POST":
        customer.delete()
        return redirect('customer_list')

    return render(
        request,
        'customers/customer_delete.html',
        {'customer': customer}
    )



@login_required
def loan_list(request):

    loans = Loan.objects.all()

    return render(
        request,
        'loans/loan_list.html',
        {'loans': loans}
    )



@login_required
def loan_create(request):

    if request.method == "POST":

        form = LoanForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('loan_list')

    else:
        form = LoanForm()

    return render(
        request,
        'loans/loan_create.html',
        {'form': form}
    )



@login_required
def loan_update(request, pk):

    loan = get_object_or_404(
        Loan,
        pk=pk
    )

    if request.method == "POST":

        form = LoanForm(
            request.POST,
            instance=loan
        )

        if form.is_valid():
            form.save()
            return redirect('loan_list')

    else:
        form = LoanForm(
            instance=loan
        )

    return render(
        request,
        'loans/loan_update.html',
        {
            'form': form,
            'loan': loan
        }
    )



@login_required
def loan_delete(request, pk):

    loan = get_object_or_404(
        Loan,
        pk=pk
    )

    if request.method == "POST":

        loan.delete()

        return redirect(
            'loan_list'
        )

    return render(
        request,
        'loans/loan_delete.html',
        {'loan': loan}
    )



@login_required
def loan_detail(request, pk):

    loan = get_object_or_404(
        Loan,
        pk=pk
    )

    context = {
        'loan': loan,
        'monthly_interest': loan.monthly_interest(),
        'total_interest': loan.total_interest(),
        'total_payable': loan.total_payable(),
        'total_paid': loan.total_paid(),
        'remaining_balance': loan.remaining_balance(),
    }

    return render(
        request,
        'loans/loan_detail.html',
        context
    )




@login_required
def payment_list(request):

    payments = Payment.objects.all()

    return render(
        request,
        'payments/payment_list.html',
        {'payments': payments}
    )



@login_required
def payment_create(request):

    if request.method == "POST":

        form = PaymentForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            return redirect(
                'payment_list'
            )

    else:

        form = PaymentForm()

    return render(
        request,
        'payments/payment_create.html',
        {'form': form}
    )



@login_required
def payment_detail(request, pk):

    payment = get_object_or_404(
        Payment,
        pk=pk
    )

    return render(
        request,
        'payments/payment_detail.html',
        {'payment': payment}
    )



@login_required
def due_loans(request):

    loans = Loan.objects.filter(
        status='Active'
    )

    today = date.today()

    for loan in loans:

        loan.days_remaining = (
            loan.due_date - today
        ).days

    return render(
        request,
        'reports/due_loans.html',
        {'loans': loans}
    )



@login_required
def overdue_loans(request):

    loans = Loan.objects.filter(
        due_date__lt=date.today(),
        status='Active'
    )

    for loan in loans:

        loan.days_overdue = (
            date.today() -
            loan.due_date
        ).days

    return render(
        request,
        'reports/overdue_loans.html',
        {
            'overdue_loans': loans
        }
    )



@login_required
def monthly_report(request):

    payments = Payment.objects.all()

    monthly_data = []

    for payment in payments:

        monthly_data.append({
            'month': payment.payment_date.strftime("%B %Y"),
            'total': payment.amount_paid
        })

    return render(
        request,
        'reports/monthly_report.html',
        {
            'monthly_data': monthly_data
        }
    )




@login_required
def customer_statement(request, pk):

    customer = get_object_or_404(
        Customer,
        pk=pk
    )

    return render(
        request,
        'reports/customer_statement.html',
        {
            'customer': customer
        }
    )





