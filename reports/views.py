from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from subscriptions.models import Subscription
from subscriptions.serializers import SubscriptionSerializer
from django.http import HttpResponse
import csv

class CustomReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        category = request.GET.get('category')
        min_price = request.GET.get('min_price')
        max_price = request.GET.get('max_price')
        start_date = request.GET.get('start_date')
        end_date = request.GET.get('end_date')

        queryset = Subscription.objects.filter(user=request.user)

        if category:
            queryset = queryset.filter(category__name__icontains=category)
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)
        if start_date:
            queryset = queryset.filter(next_payment_date__gte=start_date)
        if end_date:
            queryset = queryset.filter(next_payment_date__lte=end_date)

        serializer = SubscriptionSerializer(queryset, many=True)
        return Response(serializer.data)
class ExportCSVReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = Subscription.objects.filter(user=request.user)

        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="subscriptions_report.csv"'

        writer = csv.writer(response)
        writer.writerow(['Name', 'Category', 'Price', 'Billing Cycle', 'Next Payment'])

        for sub in queryset:
            writer.writerow([sub.name, sub.category.name if sub.category else '', sub.price, sub.billing_cycle, sub.next_payment_date])

        return response
