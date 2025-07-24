from rest_framework import generics, permissions
from subscriptions.models import Subscription
from subscriptions.serializers import SubscriptionSerializer
from datetime import date
from rest_framework.views import APIView
from django.http import HttpResponse
from reportlab.pdfgen import canvas

# 1. عرض الاشتراكات المدفوعة (قبل اليوم الحالي)
class PaymentHistoryView(generics.ListAPIView):
    serializer_class = SubscriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Subscription.objects.filter(user=self.request.user, next_payment_date__lt=date.today())

# 2. توليد فاتورة PDF لاشتراك معين
class InvoicePDFView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk):
        try:
            subscription = Subscription.objects.get(pk=pk, user=request.user)
        except Subscription.DoesNotExist:
            return HttpResponse(status=404)

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="invoice_{subscription.id}.pdf"'

        p = canvas.Canvas(response)
        p.setFont("Helvetica", 14)
        p.drawString(100, 800, f"Invoice for Subscription #{subscription.id}")
        p.drawString(100, 770, f"Name: {subscription.name}")
        p.drawString(100, 740, f"Price: ${subscription.price}")
        p.drawString(100, 710, f"Billing Cycle: {subscription.billing_cycle}")
        p.drawString(100, 680, f"Next Payment Date: {subscription.next_payment_date}")
        p.drawString(100, 650, f"User: {request.user.email}")
        p.showPage()
        p.save()
        return response
