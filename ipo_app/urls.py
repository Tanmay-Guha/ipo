from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import IPOViewSet, home_view

router = DefaultRouter()
router.register(r'ipo', IPOViewSet)

urlpatterns = [
    path('', home_view, name='home'),
    path('api/', include(router.urls)),
]
