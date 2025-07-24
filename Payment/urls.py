from django.urls import path
from .views import PaymentHistoryView, InvoicePDFView

urlpatterns = [
    path('history/', PaymentHistoryView.as_view(), name='payment-history'),
    path('invoice/<int:pk>/', InvoicePDFView.as_view(), name='payment-invoice'),
]
