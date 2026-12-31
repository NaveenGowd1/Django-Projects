from django.shortcuts import redirect, render
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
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

def login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('Home')
        else:
            form.errors
            
    else:
        form = AuthenticationForm()
        
    context = {'form':form}
    return render(request, 'login.html', context)
