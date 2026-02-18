from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('username', 'email', 'company', 'role', 'is_staff')
    list_filter = ('role', 'company')

    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('company', 'role', 'phone')}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('company', 'role', 'phone')}),
    )


admin.site.register(User, CustomUserAdmin)
