from django.urls import path
from .views import AutomobileListCreateView, AutomobileDetailUpdateDeleteAPIView

urlpatterns = [
    path('automobiles/', AutomobileListCreateView.as_view(), name='automobiles'),
    path('automobiles/<int:automobile_id>/', AutomobileDetailUpdateDeleteAPIView.as_view(), name='automobiles'),
]