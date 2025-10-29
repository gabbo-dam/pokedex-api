from django.contrib import admin
from .models import Pokemon

@admin.register(Pokemon)
class PokemonAdmin(admin.ModelAdmin):
    list_display = ("pokedex_id", "name", "type_primary", "hp", "attack", "defense")
    search_fields = ("name", "type_primary")
    list_filter = ("type_primary",)
