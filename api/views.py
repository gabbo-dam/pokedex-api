from django.shortcuts import render
from rest_framework import viewsets, filters
from .models import Pokemon
from .serializers import PokemonSerializer

class PokemonViewSet(viewsets.ModelViewSet):
    queryset = Pokemon.objects.all()
    serializer_class = PokemonSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "type_primary", "type_secondary"]
    ordering_fields = ["pokedex_id", "attack", "defense", "hp"]
