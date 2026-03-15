from django.http import HttpResponseForbidden
from django.shortcuts import redirect


class AdminSuperuserOnlyMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith('/admin/'):
            if not request.user.is_authenticated:
                return redirect('/accounts/login/?next=/admin/')
            if not request.user.is_superuser:
                return HttpResponseForbidden('Bạn không có quyền truy cập trang quản trị.')
        return self.get_response(request)
