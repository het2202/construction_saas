from django.shortcuts import redirect
from django.utils.timezone import now


class SubscriptionMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        # Allow admin and login paths
        allowed_paths = [
            '/login/',
            '/admin/',
            '/media/',
        ]

        if request.path.startswith(tuple(allowed_paths)):
            return self.get_response(request)

        if request.user.is_authenticated:

            # Allow Django superuser always
            if request.user.is_superuser:
                return self.get_response(request)

            company = request.user.company

            if company and company.subscription_expiry < now().date():
                return redirect('subscription_expired')

        return self.get_response(request)
