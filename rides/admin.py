from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Cab, Destination, RideRequest, User

admin.site.register(User, UserAdmin)
admin.site.register(Destination)
admin.site.register(Cab)

@admin.action(description="Cancel selected waiting requests")
def cancel_requests(modeladmin, request, queryset):
    queryset.filter(status="waiting").update(status="cancelled")


@admin.register(RideRequest)
class RideRequestAdmin(admin.ModelAdmin):
    list_display = ["student", "destination", "date", "time_slot", "status"]
    actions = [cancel_requests]
