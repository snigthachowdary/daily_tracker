from django.urls import include
from rest_framework.routers import DefaultRouter
from .views import TrackerViewSet
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
router = DefaultRouter()
router.register(r'tracker', TrackerViewSet, basename='tracker')

urlpatterns = [
    path('', include(router.urls)),
]

