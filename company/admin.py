from django.contrib import admin
from .models import Company, Site


admin.site.register(Company)


class SiteAdmin(admin.ModelAdmin):
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(company=request.user.company)

    def save_model(self, request, obj, form, change):
        if not obj.company:
            obj.company = request.user.company
        super().save_model(request, obj, form, change)


admin.site.register(Site, SiteAdmin)
