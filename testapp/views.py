from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from testapp.forms import SignUpForm
# Create your views here.

def start_view(request):
    return render(request, 'testapp/start.html')

def home_view(request):
    return render(request, 'testapp/home.html')
@login_required
def java_exams_view(request):
    return render(request, 'testapp/javaexams.html')
@login_required
def python_exams_view(request):
    return render(request, 'testapp/pythonexams.html')
@login_required
def frontend_exams_view(request):
    return render(request, 'testapp/frontendexams.html')
def logout_view(request):
    return render(request,'testapp/logout.html')

from django.http import HttpResponseRedirect
def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)   # form data lo
        if form.is_valid():               # valid check karo
            user = form.save(commit=False)   # abhi DB me save mat karo
            user.set_password(user.password)  # password ko hash karo
            user.save()                       # ab DB me save karo
            return HttpResponseRedirect('/accounts/login')
    else:
        form = SignUpForm()
    return render(request, 'testapp/signup.html', {'form': form})
