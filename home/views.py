from django.shortcuts import redirect, render
from .forms import RegistrationForm
from django.contrib.auth.models import User
from .models import Profile
from django.contrib import messages

# Create your views here.
def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def faq(request):
    return render(request, 'faq.html')

def packages(request):
    return render(request, 'packages.html')

def contact(request):
    return render(request, 'contact.html')


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        print(form.errors)
        # print(form.is_valid())
        # print(form.cleaned_data)
        # print(request.POST)
        if form.is_valid():
            # Create a new User object
            user = form.save(commit=True)
            messages.success(request, 'Account for ' + user.username + '  was created successfully')
            
            # Create a Profile object for the user
            Profile.objects.create(
                user=user,
                mobile_number=form.cleaned_data['mobile'],
                country=form.cleaned_data['country'],
            )
            
            # Redirect to the login page or any other page as needed
            return redirect('login')
    else:
        form = RegistrationForm()

    context = {'form': form}
    return render(request, 'register.html', context)