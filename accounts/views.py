from django.shortcuts import render
from django.contrib.auth import authenticate, login
from .forms import CustomUserCreationForm  
from django.shortcuts import redirect

# Create your views here.

def singup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Log the user in after successful signup
            return redirect('home')  # Redirect to home page after signup
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/signup.html', {'form': form})