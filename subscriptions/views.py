from rest_framework import viewsets, permissions
from .models import Subscription
from .serializers import SubscriptionSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.core.mail import send_mail
from datetime import date
from datetime import datetime
from django.db.models import Sum
class SubscriptionViewSet(viewsets.ModelViewSet):
    serializer_class = SubscriptionSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset =Subscription.objects.all()


    def get_queryset(self):
        return Subscription.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class SendNotificationView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # جلب الاشتراكات اللي ميعادها قرب أو جا
        subscriptions = Subscription.objects.filter(
            user=request.user,
            next_payment_date__lte=date.today()
        )

        # بعت إيميل لكل اشتراك
        for sub in subscriptions:
            send_mail(
                subject=f'Reminder: {sub.name} Payment Due',
                message=f'Your subscription for {sub.name} is due on {sub.next_payment_date}.',
                from_email='noreply@digitalmanager.com',
                recipient_list=[request.user.email],
                fail_silently=True
            )

        # رد بسيط بيقول إنه تمام
        return Response({'message': 'Reminder emails sent successfully ✅'})

class MonthlyReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # نجيب الشهر الحالي والسنة
        today = datetime.today()
        current_month = today.month
        current_year = today.year

        # نفلتر الاشتراكات اللي ميعاد دفعها في نفس الشهر والسنة
        user_subs = Subscription.objects.filter(
            user=request.user,
            next_payment_date__month=current_month,
            next_payment_date__year=current_year
        )

        # نحسب مجموع الأسعار
        total_cost = user_subs.aggregate(Sum('price'))['price__sum'] or 0

        return Response({
            'month': today.strftime("%B"),
            'year': current_year,
            'total_spent': total_cost,
            'subscriptions_count': user_subs.count()
        })
class EndedSubscriptionsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        today = timezone.now().date()
        ended_subs = Subscription.objects.filter(user=user, next_payment_date__lt=today)
        serializer = SubscriptionSerializer(ended_subs, many=True)
        return Response(serializer.data)



class NearExpirySubscriptionsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        today = timezone.now().date()
        three_days_later = today + timedelta(days=3)
        user = request.user
        near_expiry = Subscription.objects.filter(
            user=user,
            next_payment_date__gte=today,
            next_payment_date__lte=three_days_later
        )
        serializer = SubscriptionSerializer(near_expiry, many=True)
        return Response(serializer.data)



class DuplicateSubscriptionView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        # بنجيب الاشتراك الأصلي
        original = get_object_or_404(Subscription, pk=pk, user=request.user)

        # بننشئ نسخة جديدة بنفس البيانات مع تغيير الاسم والتاريخ
        duplicated = Subscription.objects.create(
            name=original.name + " (Copy)",
            category=original.category,
            price=original.price,
            billing_cycle=original.billing_cycle,
            next_payment_date=timezone.now().date(),  # نبدأه من النهاردة
            user=request.user
        )

        serializer = SubscriptionSerializer(duplicated)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class MonthlyReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        # بنجمع المصاريف الشهرية حسب تاريخ الدفع
        monthly_data = (
            Subscription.objects
            .filter(user=user)
            .annotate(month=TruncMonth('next_payment_date'))  # بنحدد الشهر
            .values('month')  # بنختار الشهر بس
            .annotate(total_spent=Sum('price'))  # بنحسب مجموع الأسعار
            .order_by('month')  # نرتبهم حسب التاريخ
        )

        return Response(monthly_data)



class YearlyReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        # بنحسب المجموع حسب السنة
        yearly_data = (
            Subscription.objects
            .filter(user=user)
            .annotate(year=TruncYear('next_payment_date'))  # ← نحدد السنة
            .values('year')  # نعرض السنة
            .annotate(total_spent=Sum('price'))  # ← نجيب إجمالي المصروف
            .order_by('year')  # ← ترتيب حسب السنة
        )

        return Response(yearly_data)



class SendNotificationView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        today = timezone.now().date()
        upcoming_date = today + timedelta(days=3)  # التذكير قبل 3 أيام

        # الاشتراكات اللي تاريخ دفعها قرب
        upcoming_subs = Subscription.objects.filter(
            user=user,
            next_payment_date__range=[today, upcoming_date]
        )

        if not upcoming_subs.exists():
            return Response({"message": "No upcoming subscriptions found."})

        reminders = []
        for sub in upcoming_subs:
            reminders.append({
                "name": sub.name,
                "next_payment_date": sub.next_payment_date,
                "price": sub.price,
                "message": f"Reminder: Your subscription to {sub.name} is due on {sub.next_payment_date}"
            })

        # هنا تقدر تبعت بريد أو إشعار حقيقي لاحقًا
        return Response({"reminders": reminders})