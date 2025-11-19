from django.shortcuts import render, redirect
from . import forms
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm,SetPasswordForm
from django.contrib.auth import authenticate, login, update_session_auth_hash, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
def homepage(request):
    return render(request, 'home.html')

@login_required
def profile(request):
    return render(request, 'profile.html')

def user_signup(request):
    if request.method=='POST':
        form= forms.signupform(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created Successfully')
            return redirect('user_signup')
        
    else:
        form=forms.signupform()
    return render(request, 'signup.html', {'form': form})

def user_login(request):
    if request.method=='POST':
        form=AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            username= form.cleaned_data['username']
            password= form.cleaned_data['password']
            user=authenticate(request, username=username, password=password)
            if user is not None:
                messages.success(request, 'Logged in Successfully')
                login(request,user)
                return redirect('profile')
            
        else:
            return redirect('user_login')
            
    else:
        form=AuthenticationForm()
        return render(request, 'login.html', {'form': form})
    
@login_required
def passchng2(request):
    if request.method=='POST':
        form= PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Password Updated Successfully')
            update_session_auth_hash(request, form.user)
            return redirect('profile')
        
    else:
        form=PasswordChangeForm(user=request.user)
    return render(request, 'passchng2.html', {'form': form})


@login_required
def passchng1(request):
    if request.method=='POST':
        form= SetPasswordForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Password Updated Successfully')
            update_session_auth_hash(request, form.user)
            return redirect('profile')
        
    else:
        form=SetPasswordForm(user=request.user)
    return render(request, 'passchng1.html', {'form': form})

def user_logout(request):
    logout(request)
    messages.success(request, 'Logged Out Successfully')
    return redirect(homepage)