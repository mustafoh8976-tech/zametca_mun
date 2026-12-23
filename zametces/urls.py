from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import DebtorViewSet, PlusAPIView, MinusAPIView

router = DefaultRouter()
router.register('debtors', DebtorViewSet, basename='debtor')

urlpatterns = [
    path('debtors/<int:pk>/plus/', PlusAPIView.as_view(), name='plus'),
    path('debtors/<int:pk>/minus/', MinusAPIView.as_view(), name='minus'),
]
urlpatterns += router.urls
