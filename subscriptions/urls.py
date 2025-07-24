from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r'subscriptions', SubscriptionViewSet, basename='subscription')


urlpatterns = [
    path('', include(router.urls)),

    # باقي الـ APIs
    path('notifications/send/', SendNotificationView.as_view(), name='send-notifications'),
    path('reports/monthly/', MonthlyReportView.as_view(), name='monthly-report'),
    path('reports/yearly/', YearlyReportView.as_view(), name='yearly-report'),
    path('subscriptions/ended/', EndedSubscriptionsView.as_view(), name='ended-subscriptions'),
    path('subscriptions/near-expiry/', NearExpirySubscriptionsView.as_view(), name='near-expiry-subscriptions'),
    path('subscriptions/duplicate/<int:pk>/', DuplicateSubscriptionView.as_view(), name='duplicate-subscription'),
]
