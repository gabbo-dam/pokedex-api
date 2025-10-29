# app/models.py
from django.db import models

class Pokemon(models.Model):
    name = models.CharField(max_length=50, db_index=True)
    pokedex_id = models.PositiveIntegerField(unique=True)
    type_primary = models.CharField(max_length=20)
    type_secondary = models.CharField(max_length=20, blank=True)
    hp = models.PositiveIntegerField(default=0)
    attack = models.PositiveIntegerField(default=0)
    defense = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["pokedex_id"]
