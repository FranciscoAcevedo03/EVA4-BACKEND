from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from .models import InfoRestaurante, CategoriaMenu, Plato
from .serializers import (
    InfoRestauranteSerializer,
    CategoriaMenuSerializer,
    PlatoSerializer,
)


class RestauranteAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        restaurante = InfoRestaurante.objects.first()
        if not restaurante:
            return Response(
                {"detail": "No hay información del restaurante configurada."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = InfoRestauranteSerializer(restaurante, context={'request': request})
        return Response(serializer.data)


class CategoriaMenuViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CategoriaMenu.objects.filter(activa=True)
    serializer_class = CategoriaMenuSerializer
    permission_classes = [AllowAny]


class PlatoViewSet(viewsets.ModelViewSet):
    queryset = Plato.objects.select_related('categoria').all()
    serializer_class = PlatoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]