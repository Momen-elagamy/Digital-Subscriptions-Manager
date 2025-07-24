from rest_framework.views import APIView  # لكتابة View مخصصة
from rest_framework.response import Response  # عشان نرجع بيانات JSON
from rest_framework.permissions import IsAuthenticated  # عشان نخليها لمستخدم مسجل فقط
from subscriptions.models import Subscription  # بنستخدم موديل الاشتراكات
from django.db.models import Sum, Min, Count  # دوال تجميع من Django ORM


class DashboardView(APIView):  # تعريف الكلاس
    permission_classes = [IsAuthenticated]  # لازم المستخدم يكون مسجل دخول

    def get(self, request):  # لما نستخدم GET request
        user = request.user  # بنجيب المستخدم الحالي
        subscriptions = Subscription.objects.filter(user=user)  # كل الاشتراكات بتاعته

        total_count = subscriptions.count()  # عدد الاشتراكات
        total_monthly = subscriptions.filter(billing_cycle='monthly').aggregate(Sum('price'))['price__sum'] or 0
        total_yearly = subscriptions.filter(billing_cycle='yearly').aggregate(Sum('price'))['price__sum'] or 0
        next_payment = subscriptions.aggregate(Min('next_payment_date'))['next_payment_date__min']

        top_category = subscriptions.values('category__name').annotate(count=Count('category')).order_by('-count').first()
        top_category_name = top_category['category__name'] if top_category else None

        return Response({
            'total_subscriptions': total_count,
            'total_monthly_cost': total_monthly,
            'total_yearly_cost': total_yearly,
            'next_payment_date': next_payment,
            'top_category': top_category_name
        })
