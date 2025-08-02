from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, home, add_product, edit_product, delete_product

router = DefaultRouter()
router.register(r'products', ProductViewSet)

urlpatterns = [
    # API routes
    path('api/', include(router.urls)),

    # Frontend CRUD views
    path('', home, name='home'),
    path('add/', add_product, name='add_product'),
    path('edit/<int:pk>/', edit_product, name='edit_product'),
    path('delete/<int:pk>/', delete_product, name='delete_product'),
]
