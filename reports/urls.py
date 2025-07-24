from django.urls import path
from .views import CustomReportView, ExportCSVReportView

urlpatterns = [
    path('custom/', CustomReportView.as_view(), name='custom-report'),
    path('custom/export-csv/', ExportCSVReportView.as_view(), name='custom-report-csv'),
]
