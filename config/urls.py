from rest_framework import routers

from the_app.viewsets import InvoiceViewSet


router = routers.SimpleRouter()
router.register(r"routes/the_app", InvoiceViewSet)
urlpatterns = router.urls
