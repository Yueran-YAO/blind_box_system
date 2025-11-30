from django.contrib import admin
from .models import Customer, Drink

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'rarity', 'is_unlocked']
    list_editable = ['is_unlocked']
    ordering = ['id']

@admin.register(Drink)
class DrinkAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'is_unlocked']
    list_editable = ['is_unlocked']
    ordering = ['id']