from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User   # ✅ ADD THIS
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render
from django.conf import settings
from django.http import HttpResponse
from django.core.mail import send_mail

def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")   # ✅ FIRST define
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")

def user_logout(request):
    logout(request)   # destroys session
    return redirect("login")

from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def dashboard(request):
    posts = Post.objects.filter(user=request.user)  # only user's posts
    return render(request, "dashboard.html", {"posts": posts})



def subscription(request):
    try:
        return render(request, "subscription.html", {
            "razorpay_key": settings.RAZORPAY_KEY_ID
        })
    except Exception as e:
        return HttpResponse(f"Error: {e}")
    
def payment_success(request):
    
    user_email = "test@gmail.com"   # replace with logged-in user later

    send_mail(
        subject="Subscription Activated 🎉",
        message="Your subscription is successful. Welcome to MyBlog!",
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[user_email],
        fail_silently=False,
    )

    return render(request, "success.html")