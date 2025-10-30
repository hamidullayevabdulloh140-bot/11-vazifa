from django.contrib import admin
from unfold.admin import ModelAdmin

from .models import Ads


@admin.register(Ads)
class AdsAdmin(ModelAdmin):
    list_display = ('title', 'created_at', 'is_active')
    list_filter = ('is_active','created_at')
    search_fields = ('title', 'desc')
    list_per_page = 10
    list_editable = ('is_active',)
    list_display_links = ('title','created_at')



