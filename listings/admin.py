from django.contrib import admin

from .models import Listing


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "tutor", "availability", "created_at")
    list_filter = ("category", "created_at")
    search_fields = ("title", "description", "tutor__username", "tutor__email")
