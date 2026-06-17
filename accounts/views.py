from django.shortcuts import render, redirect
from .models import User

def register(request):
    if request.method == "POST":
        User.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            password=request.POST['password'],
            image=request.FILES.get('image')
        )
        return redirect('login')
    return render(request, 'accounts/register.html')


def login_view(request):
    if request.method == "POST":
        user = User.objects.filter(
            email=request.POST['email'],
            password=request.POST['password']
        ).first()

        if user:
            request.session['user_id'] = user.id
            return redirect('dashboard')

        return render(request, 'accounts/login.html', {'error': 'Invalid Login'})

    return render(request, 'accounts/login.html')


def dashboard(request):
    if 'user_id' not in request.session:
        return redirect('login')

    return render(request, 'accounts/dashboard.html')


def logout_view(request):
    request.session.flush()
    return redirect('login')
