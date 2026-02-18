from django.contrib import admin
from django.urls import path
from accounts.views import login_view, labour_dashboard, engineer_dashboard, admin_dashboard
from materials.views import create_request, labour_requests
from materials.views import engineer_requests, approve_request, reject_request
from materials.views import material_list
from materials.views import transaction_history
from materials.views import export_transactions_excel
from materials.views import activity_logs
from django.conf import settings
from django.conf.urls.static import static
from company.views import company_settings
from company.views import subscription_expired
from django.views.generic import TemplateView
from company.views import create_payment
from company.views import upgrade




urlpatterns = [
    path('', TemplateView.as_view(template_name='landing.html'), name='landing'),
    path('admin/', admin.site.urls),
    path('login/', login_view, name='login'),
    path('labour/dashboard/', labour_dashboard, name='labour_dashboard'),
    path('engineer/dashboard/', engineer_dashboard, name='engineer_dashboard'),
    path('company/dashboard/', admin_dashboard, name='admin_dashboard'),
    path('labour/request/', create_request, name='create_request'),
    path('labour/requests/', labour_requests, name='labour_requests'),
    path('engineer/requests/', engineer_requests, name='engineer_requests'),
    path('engineer/approve/<int:request_id>/', approve_request, name='approve_request'),
    path('engineer/reject/<int:request_id>/', reject_request, name='reject_request'),
    path('engineer/dashboard/', engineer_dashboard, name='engineer_dashboard'),
    path('engineer/materials/', material_list, name='material_list'),
    path('engineer/transactions/', transaction_history, name='transaction_history'),
    path('company/export-transactions/', export_transactions_excel, name='export_transactions'),
    path('company/activity-logs/', activity_logs, name='activity_logs'),
    path('company/settings/', company_settings, name='company_settings'),
    path('subscription-expired/', subscription_expired, name='subscription_expired'),
    path('company/create-payment/', create_payment, name='create_payment'),
    path('company/upgrade/', upgrade, name='upgrade'),

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
