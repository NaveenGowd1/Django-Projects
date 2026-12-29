from django.contrib import messages

from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.contrib.auth import authenticate
from django.contrib.auth.models import User

# Create your views here.
def home(request):
    users = User.objects.all()
    return render(request, 'home.html', {'users': users})

def index(request):
    return render(request, 'index.html')


def register(request):
    if request.method == 'POST':
        
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('register')
        
        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Registration successful. You can now log in.")
        return redirect('home')
    return render(request, 'register.html')

def login(request):
    if request.method == 'POST':
        
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(
            request,
            username=username,
            password=password
        )
        if user is not None:
            messages.success(request, "Login Succesful.")
            return redirect('home')
            
        messages.error(request, "Invalid username or password.")
        return redirect('login')    
    return render(request, 'login.html')
        
            
            
