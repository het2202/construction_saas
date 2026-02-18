from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Material, MaterialRequest
from company.models import Site
from .models import ActivityLog


@login_required
def create_request(request):
    user = request.user

    if request.method == 'POST':
        material_id = request.POST.get('material')
        quantity = request.POST.get('quantity')

        material = Material.objects.get(id=material_id)

        MaterialRequest.objects.create(
            company=user.company,
            site=material.site,
            material=material,
            requested_by=user,
            quantity_requested=quantity,
            status='pending'
        )
        ActivityLog.objects.create(
        company=user.company,
        user=user,
        action=f"Created request for {material.name} ({quantity} units)"
)


        return redirect('labour_requests')

    materials = Material.objects.filter(company=user.company)

    return render(request, 'labour/create_request.html', {'materials': materials})
@login_required
def labour_requests(request):
    requests = MaterialRequest.objects.filter(
        requested_by=request.user
    )

    return render(request, 'labour/request_list.html', {'requests': requests})
from django.shortcuts import get_object_or_404
from .models import StockTransaction


@login_required
def engineer_requests(request):
    user = request.user

    requests = MaterialRequest.objects.filter(
        company=user.company,
        status='pending'
    )

    return render(request, 'engineer/request_list.html', {'requests': requests})


@login_required
def approve_request(request, request_id):
    user = request.user

    material_request = get_object_or_404(
        MaterialRequest,
        id=request_id,
        company=user.company
    )

    if material_request.status == 'pending':

        approved_qty = material_request.quantity_requested

        material = material_request.material

        if material.current_stock >= approved_qty:

            # Deduct stock
            material.current_stock -= approved_qty
            material.save()
            from .models import ActivityLog

            # Update request
            material_request.status = 'approved'
            material_request.quantity_approved = approved_qty
            material_request.approved_by = user
            material_request.save()

            # Create transaction
            StockTransaction.objects.create(
                company=user.company,
                material=material,
                quantity_change=approved_qty,
                transaction_type='deduction',
                reference_request=material_request,
                performed_by=user
            )
            ActivityLog.objects.create(
            company=user.company,
            user=user,
            action=f"Approved {material.name} request ({approved_qty} units)"
)


    return redirect('engineer_requests')


@login_required
def reject_request(request, request_id):
    user = request.user

    material_request = get_object_or_404(
        MaterialRequest,
        id=request_id,
        company=user.company
    )

    material_request.status = 'rejected'
    material_request.approved_by = user
    material_request.save()

    return redirect('engineer_requests')
@login_required
def material_list(request):
    user = request.user

    materials = Material.objects.filter(
        company=user.company
    )

    return render(request, 'engineer/material_list.html', {
        'materials': materials
    })
@login_required
def transaction_history(request):
    user = request.user

    transactions = StockTransaction.objects.filter(
        company=user.company
    ).order_by('-timestamp')

    return render(request, 'engineer/transactions.html', {
        'transactions': transactions
    })
import openpyxl
from django.http import HttpResponse
from django.utils.timezone import now


@login_required
def export_transactions_excel(request):
    user = request.user

    transactions = StockTransaction.objects.filter(
        company=user.company
    ).order_by('-timestamp')

    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Transactions"

    # Header Row
    headers = [
        "Material",
        "Type",
        "Quantity",
        "Performed By",
        "Date"
    ]

    sheet.append(headers)

    # Data Rows
    for t in transactions:
        sheet.append([
            t.material.name,
            t.transaction_type,
            t.quantity_change,
            t.performed_by.username,
            t.timestamp.strftime("%Y-%m-%d %H:%M")
        ])

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    filename = f"transactions_{now().strftime('%Y_%m_%d')}.xlsx"
    response['Content-Disposition'] = f'attachment; filename={filename}'

    workbook.save(response)

    return response
@login_required
def activity_logs(request):
    user = request.user

    logs = ActivityLog.objects.filter(
        company=user.company
    ).order_by('-timestamp')

    return render(request, 'company/activity_logs.html', {
        'logs': logs
    })
