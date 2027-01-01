from django.shortcuts import redirect, render
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
# Create your views here.

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
        else:
            form.errors
    
    else:
        form = UserCreationForm()
    
    context = {'form' : form}
    return render(request, 'register.html', context)


def login_func(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            
            return redirect('home')
        else:
            form.errors
            
    else:
        form = AuthenticationForm()
        
    context = {'form':form}
    return render(request, 'login.html', context)

def logout_func(request):
    logout(request)
    return redirect('home')
