from rest_framework import serializers
from .models import InfoRestaurante, CategoriaMenu, Plato


class InfoRestauranteSerializer(serializers.ModelSerializer):
    class Meta:
        model = InfoRestaurante
        fields = '__all__'


class CategoriaMenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaMenu
        fields = '__all__'


class PlatoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.ReadOnlyField(source='categoria.nombre')

    class Meta:
        model = Plato
        fields = [
            'id',
            'codigo',
            'nombre',
            'descripcion',
            'precio',
            'disponible',
            'es_vegano',
            'imagen',
            'categoria',
            'categoria_nombre',
        ]

    def validate_precio(self, value):
        if value <= 0:
            raise serializers.ValidationError("El precio debe ser mayor a cero.")
        return value

    def validate_codigo(self, value):
        if value.strip().upper().endswith('-TST'):
            raise serializers.ValidationError("Código reservado para pruebas internas.")
        return value