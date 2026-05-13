from django.http import HttpResponse
from functools import wraps

def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponse("Login qilinmagan ❌")

        if not hasattr(request.user, 'role'):
            return HttpResponse("Role yo‘q ❌")

        if request.user.role != 'admin':
            return HttpResponse("Ruxsat yo‘q ❌")

        return view_func(request, *args, **kwargs)
    return wrapper