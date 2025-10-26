from django.urls import path
from .views import FirstAPIView, GetProductsAPIView

urlpatterns = [
    path('hello/', FirstAPIView.as_view()),
    path('products/', GetProductsAPIView.as_view()),
]