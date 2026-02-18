from django.contrib import admin
from .models import Material, MaterialRequest, StockTransaction


class MaterialAdmin(admin.ModelAdmin):
    list_display = ('name', 'site', 'current_stock', 'minimum_stock_level', 'cost_per_unit')

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(company=request.user.company)

    def save_model(self, request, obj, form, change):
        if not obj.company:
            obj.company = request.user.company
        super().save_model(request, obj, form, change)


class MaterialRequestAdmin(admin.ModelAdmin):
    list_display = (
        'material',
        'site',
        'quantity_requested',
        'quantity_approved',
        'status',
        'requested_by',
        'approved_by',
        'created_at'
    )

    list_filter = ('status', 'site')

    def save_model(self, request, obj, form, change):
        # If approving request
        if obj.status == 'approved' and obj.quantity_approved:

            material = obj.material

            if material.current_stock < obj.quantity_approved:
                raise ValueError("Not enough stock available.")

            # Deduct stock
            material.current_stock -= obj.quantity_approved
            material.save()

            # Create transaction
            StockTransaction.objects.create(
                company=obj.company,
                material=material,
                quantity_change=obj.quantity_approved,
                transaction_type='deduction',
                reference_request=obj,
                performed_by=obj.approved_by
            )

        super().save_model(request, obj, form, change)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(company=request.user.company)


class StockTransactionAdmin(admin.ModelAdmin):
    list_display = (
        'material',
        'transaction_type',
        'quantity_change',
        'performed_by',
        'timestamp'
    )

    list_filter = ('transaction_type',)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(company=request.user.company)


admin.site.register(Material, MaterialAdmin)
admin.site.register(MaterialRequest, MaterialRequestAdmin)
admin.site.register(StockTransaction, StockTransactionAdmin)

