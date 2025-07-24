from django.urls import path
from .views import RegisterView, userprofileview
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('profile/', userprofileview.as_view(), name='profile'),
    
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),        # Login
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),  
]



