from django.urls import path
from . import views  # Make sure you are importing your views


urlpatterns = [
    # Example pattern:
    path('', views.dashboard, name='dashboard'),
    path('login/',views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout'),

    path('customers/',views.customer_list,name='customer_list'),
    path('customers/add/',views.customer_create,name='customer_create'),
    path('customers/edit/<int:pk>/',views.customer_update,name='customer_update'),
    path('customers/delete/<int:pk>/',views.customer_delete,name='customer_delete'),


    # LOANS
path('loans/', views.loan_list, name='loan_list'),
path('loans/add/', views.loan_create, name='loan_create'),
path('loans/<int:pk>/', views.loan_detail, name='loan_detail'),
path('loans/edit/<int:pk>/', views.loan_update, name='loan_update'),
path('loans/delete/<int:pk>/', views.loan_delete, name='loan_delete'),

# PAYMENTS
path('payments/', views.payment_list, name='payment_list'),
path('payments/add/', views.payment_create, name='payment_create'),
path('payments/<int:pk>/', views.payment_detail, name='payment_detail'),

# REPORTS
path('reports/due/', views.due_loans, name='due_loans'),
path('reports/overdue/', views.overdue_loans, name='overdue_loans'),
path('reports/monthly/', views.monthly_report, name='monthly_report'),
path('reports/customer/<int:pk>/', views.customer_statement, name='customer_statement'),

]