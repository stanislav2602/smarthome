from django.urls import path
from . import views

urlpatterns = [
    path('sensors/', views.SensorListCreateView.as_view(), name='sensor-list-create'),
    path('sensors/<int:pk>/', views.SensorRetrieveUpdateDestroyView.as_view(), name='sensor-retrieve-update-destroy'),
    path('sensors/<int:pk>/detail/', views.SensorDetailView.as_view(), name='sensor-detail'),
    path('measurements/', views.MeasurementCreateView.as_view(), name='measurement-create'),
]