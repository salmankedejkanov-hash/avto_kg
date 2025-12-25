from django.contrib import admin
from .models import Car, Scooter


class CarAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'year', 'color', 'price')
    search_fields = ('brand',)
    list_filter = ('brand', 'model', 'color', 'price')


class ScooterAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'year', 'color', 'price')
    search_fields = ('brand', 'model')
    list_filter = ('brand', 'model', 'color', 'price')

admin.site.register(Car, CarAdmin)
admin.site.register(Scooter, ScooterAdmin)




