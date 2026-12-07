from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.core.exceptions import PermissionDenied
from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt, csrf_protect
from django.views.decorators.http import require_POST, require_safe

from .forms import HireForm, SignInForm
from .roles import Role, assigned_role


class SignInView(LoginView):
    authentication_form = SignInForm
    template_name = "access/login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse("hub")


class SignOutView(LogoutView):
    def get_success_url(self):
        return reverse("login")


@require_safe
@never_cache
@login_required(redirect_field_name=None)
def hub(request):
    role = assigned_role(request.user)
    if role is None:
        raise PermissionDenied
    return render(request, "access/hub.html", {"role": role, "can_hire": role == Role.HR})


@require_safe
@never_cache
@login_required(redirect_field_name=None)
def hire_form(request):
    if assigned_role(request.user) != Role.HR:
        raise PermissionDenied
    return render(request, "access/hire.html", {"form": HireForm()})


@csrf_exempt
@require_POST
@never_cache
def submit_hire(request):
    # Resolve access before CSRF so direct signed-out and non-HR requests get 401 and 403.
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Sign in to continue."}, status=401)
    if assigned_role(request.user) != Role.HR:
        return JsonResponse({"error": "This action requires the HR role."}, status=403)
    return validate_hire(request)


@csrf_protect
def validate_hire(request):
    form = HireForm(request.POST)
    if not form.is_valid():
        return render(request, "access/hire.html", {"form": form}, status=400)

    # EDELP-10 owns the detailed validation rules and the employee/event transaction.
    return render(request, "access/hire.html", {"form": form, "registration_pending": True}, status=501)
