from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RestauranteAPIView, CategoriaMenuViewSet, PlatoViewSet

router = DefaultRouter()
router.register(r'categorias', CategoriaMenuViewSet, basename='categorias')
router.register(r'platos', PlatoViewSet, basename='platos')

urlpatterns = [
    path('restaurante/', RestauranteAPIView.as_view(), name='restaurante'),
    path('', include(router.urls)),
]