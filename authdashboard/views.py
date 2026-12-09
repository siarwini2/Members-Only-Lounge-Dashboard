
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        return render(request, 'authdashboard/login.html', {
            'error': 'Invalid username or password.'
        })

    return render(request, 'authdashboard/login.html')


@login_required
def dashboard(request):
    return render(request, 'authdashboard/dashboard.html')


def logout_view(request):
    if request.method == 'POST':
        logout(request)

    return redirect('login')
