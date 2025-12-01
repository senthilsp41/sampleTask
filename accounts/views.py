from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User

def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect('signup')
        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect('signup')
        else:
            user = User.objects.create(username=username, email=email, password=password)
            messages.success(request, "Account created successfully! Please log in.")
            return redirect('login')

    return render(request, 'accounts/signup.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        try:
            user = User.objects.get(username=username, password=password)
            request.session['user_id'] = user.id   # ✅ Save session
            return redirect('index')
        except User.DoesNotExist:
            messages.error(request, "Invalid username or password.")
            return redirect('login')

    return render(request, 'accounts/login.html')


def logout_view(request):
    if 'user_id' in request.session:
        del request.session['user_id']
    return redirect('index')


def index(request):
    user_id = request.session.get('user_id')
    user = None
    if user_id:
        user = User.objects.filter(id=user_id).first()
    return render(request, 'accounts/index.html', {'user': user})
