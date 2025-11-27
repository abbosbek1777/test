from django.urls import path
from .views import PhoneListApiView, PhoneEditApiView, PhoneDeleteApiView, PhoneMixedApiView, PhoneDetailApiView,PhoneCreateApiView

urlpatterns = [
    path('phone/', PhoneListApiView.as_view()),
    path('phone/create/',PhoneCreateApiView.as_view()),
    path('phone/edit/<int:pk>/', PhoneEditApiView.as_view()),
    path('phone/delete/<int:pk>/', PhoneDeleteApiView.as_view()),
    path('phone/<int:pk>/', PhoneDetailApiView.as_view()),
    path('phone/mix/<int:pk>/',PhoneMixedApiView.as_view())
]