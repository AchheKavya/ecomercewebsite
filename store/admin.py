
from django.contrib import admin
from .models import *

@admin.register(Product)
class productadmin(admin.ModelAdmin):
    list_display=('name','price')
    search_fields=('name',)
admin.site.register(Category)