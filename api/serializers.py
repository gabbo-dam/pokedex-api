from rest_framework import serializers
from .models import Pokemon

class PokemonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pokemon
        fields = "__all__"

    def validate_hp(self, value):
        if value < 0:
            raise serializers.ValidationError("HP cannot be negative.")
        return value
