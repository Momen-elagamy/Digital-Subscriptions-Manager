from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from subscriptions.models import Subscription
from django.utils.dateparse import parse_date

class CalendarView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        start_date = request.query_params.get('start')
        end_date = request.query_params.get('end')

        subscriptions = Subscription.objects.filter(user=request.user)

        if start_date and end_date:
            subscriptions = subscriptions.filter(
                next_payment_date__range=(parse_date(start_date), parse_date(end_date))
            )

        data = [
            {
                "title": sub.name,
                "date": sub.next_payment_date
            }
            for sub in subscriptions
        ]

        return Response(data)
