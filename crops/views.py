from django.shortcuts import render, redirect

def dashboard(request):
    return render(request, "dashboard.html")

def manual_redirect(request):
    return redirect("/#manual")

def auto_detect_redirect(request):
    return redirect("/#autodetect")
