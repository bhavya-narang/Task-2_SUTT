from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Cab, Destination, RideRequest, User

admin.site.register(User, UserAdmin)
admin.site.register(Destination)
admin.site.register(Cab)
admin.site.register(RideRequest)
