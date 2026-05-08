from django.urls import path
from apps.users.views.register import RegisterAPIView, LoginAPIView, MeAPIView
from apps.users.views.devices import UserDeviceListCreateAPIView, UserDeviceDestroyAPIView

app_name = 'users'

urlpatterns = [
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('me/', MeAPIView.as_view(), name='me'),
    path('devices/', UserDeviceListCreateAPIView.as_view(), name='list-create-devices'),
    path('devices/<str:device_id>/', UserDeviceDestroyAPIView.as_view(), name='delete-device'),
]