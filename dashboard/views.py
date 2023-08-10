from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ObjectDoesNotExist
from home.models import Profile

@login_required(login_url='login')
def dashboard(request):
    try:
        profile = Profile.objects.get(user=request.user)
        context = {'profile': profile}
    except ObjectDoesNotExist:
        context = {}

    return render(request, 'dashboard/dashboard.html', context)


@login_required(login_url='login')
def profile_settings(request):
    return render(request, 'dashboard/profile_settings.html')

@login_required(login_url='login')
def deposit(request):
    return render(request, 'dashboard/deposit.html')

@login_required(login_url='login')
def deposit_history(request):
    return render(request, 'dashboard/deposit/history.html')

@login_required(login_url='login')
def referrals(request):
    return render(request, 'dashboard/referrals.html')

@login_required(login_url='login')
def signals(request):
    return render(request, 'dashboard/signals.html')

@login_required(login_url='login')
def tickets(request):
    return render(request, 'dashboard/tickets.html')

@login_required(login_url='login')
def transactions(request):
    return render(request, 'dashboard/transactions.html')