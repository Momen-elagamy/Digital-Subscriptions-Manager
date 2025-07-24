from django.db import models
from django.conf import settings
from subscriptions.models import Subscription


class Payment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    subscription = models.ForeignKey(Subscription, on_delete=models.CASCADE)

    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)

    payment_method = models.CharField(max_length=50, choices=[
        ('credit_card', 'Credit Card'),
        ('paypal', 'PayPal'),
        ('bank_transfer', 'Bank Transfer'),
        ('cash', 'Cash'),
        ('other', 'Other'),
    ])

    transaction_id = models.CharField(max_length=100, blank=True, null=True)
    invoice_file = models.FileField(upload_to='invoices/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.email} - {self.subscription.name} - {self.amount}"
