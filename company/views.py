from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Company
from django.conf import settings


@login_required
def company_settings(request):
    company = request.user.company

    if request.method == 'POST':
        company.name = request.POST.get('name')
        company.subscription_plan = request.POST.get('subscription_plan')

        if request.FILES.get('logo'):
            company.logo = request.FILES['logo']

        company.save()

        return redirect('company_settings')

    return render(request, 'company/settings.html', {
        'company': company
    })
def subscription_expired(request):
    return render(request, 'company/subscription_expired.html')
import razorpay
from django.conf import settings
from django.shortcuts import render
from django.http import JsonResponse

def create_payment(request):

    client = razorpay.Client(auth=(
        settings.RAZORPAY_KEY_ID,
        settings.RAZORPAY_KEY_SECRET
    ))

    data = {
        "amount": 999900,  # ₹9,999 in paise
        "currency": "INR",
        "payment_capture": 1
    }

    order = client.order.create(data=data)

    return JsonResponse(order)
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required
def upgrade(request):
    return render(request, "company/upgrade.html", {
        "RAZORPAY_KEY_ID": settings.RAZORPAY_KEY_ID
    })
