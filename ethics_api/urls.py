from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from api.views import SecureTestView, IncidentAnalysisView

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Protected endpoints
    path('api/secure/', SecureTestView.as_view(), name='secure'),
    path('api/incident/analyze/', IncidentAnalysisView.as_view(), name='incident_analyze'),
]
