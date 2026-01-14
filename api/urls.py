from rest_framework import routers
from .views import CarViewSet, BookingViewSet

router = routers.DefaultRouter()
router.register(r'cars', CarViewSet)
router.register(r'bookings', BookingViewSet)

urlpatterns = router.urls
