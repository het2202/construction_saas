from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.db import models



def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)

            # Role based redirect
            if user.role == 'labour':
                return redirect('labour_dashboard')
            elif user.role == 'engineer':
                return redirect('engineer_dashboard')
            elif user.role == 'admin':
                return redirect('admin_dashboard')
            print("USER AUTH:", user)


        else:
            messages.error(request, "Invalid credentials")

    return render(request, 'login.html')
from django.contrib.auth.decorators import login_required


@login_required
def labour_dashboard(request):
    return render(request, 'dashboard.html', {'role': 'Labour'})


@login_required
def engineer_dashboard(request):
    return render(request, 'dashboard.html', {'role': 'Engineer'})


from django.db.models import Sum
from django.utils.timezone import now
from materials.models import StockTransaction, Material
from accounts.models import User
from django.db.models.functions import TruncMonth


@login_required
def admin_dashboard(request):
    user = request.user

    total_materials = Material.objects.filter(
        company=user.company
    ).count()

    total_users = User.objects.filter(
        company=user.company
    ).count()

    total_requests = MaterialRequest.objects.filter(
        company=user.company
    ).count()

    # Monthly consumption chart data
    monthly_data = (
        StockTransaction.objects
        .filter(company=user.company, transaction_type='deduction')
        .annotate(month=TruncMonth('timestamp'))
        .values('month')
        .annotate(total=Sum('quantity_change'))
        .order_by('month')
    )

    labels = [m['month'].strftime("%b %Y") for m in monthly_data]
    values = [float(m['total']) for m in monthly_data]
    from company.models import Site
    from django.db.models import Count


    # Site-wise request count
    site_requests = (
        MaterialRequest.objects
        .filter(company=user.company)
        .values('site__name')
        .annotate(total_requests=Count('id'))
    )

    # Site-wise consumption
    site_consumption = (
        StockTransaction.objects
        .filter(company=user.company, transaction_type='deduction')
        .values('material__site__name')
        .annotate(total_consumed=Sum('quantity_change'))
    )


    return render(request, 'company/dashboard.html', {
    'total_materials': total_materials,
    'total_users': total_users,
    'total_requests': total_requests,
    'chart_labels': labels,
    'chart_values': values,
    'site_requests': site_requests,
    'site_consumption': site_consumption,
})



@login_required
def labour_dashboard(request):
    user = request.user

    my_requests = MaterialRequest.objects.filter(
        requested_by=user
    ).order_by('-created_at')[:5]

    return render(request, 'labour/dashboard.html', {
        'requests': my_requests
    })
from materials.models import Material, MaterialRequest
from django.db.models import Count


from django.db import models
from materials.models import Material, MaterialRequest


@login_required
def engineer_dashboard(request):
    user = request.user

    pending_requests = MaterialRequest.objects.filter(
        company=user.company,
        status='pending'
    ).count()

    total_materials = Material.objects.filter(
        company=user.company
    ).count()

    low_stock_items = Material.objects.filter(
        company=user.company,
        current_stock__lte=models.F('minimum_stock_level')
    )

    low_stock_count = low_stock_items.count()

    return render(request, 'engineer/dashboard.html', {
        'pending_requests': pending_requests,
        'total_materials': total_materials,
        'low_stock_count': low_stock_count,
        'low_stock_items': low_stock_items[:5]
    })
