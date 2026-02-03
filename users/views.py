from django.shortcuts import render, get_object_or_404, redirect
from .models import userinfo
from django.urls import reverse

def user_list(request):
    users = userinfo.objects.all()
    return render(request, "users/user_list.html", {"users": users})

def user_create(request):
    if request.method == "POST":
        name = request.POST["name"]
        email = request.POST["email"]
        mobile_number = request.POST["mobile_number"]
        registration_number = request.POST["registration_number"]
        userinfo.objects.create(
            name=name,
            email=email,
            mobile_number=mobile_number,
            registration_number=registration_number,
        )
        return redirect("user_list")
    return render(request, "users/user_form.html")

def user_update(request, pk):
    user = get_object_or_404(userinfo, pk=pk)
    if request.method == "POST":
        user.name = request.POST["name"]
        user.email = request.POST["email"]
        user.mobile_number = request.POST["mobile_number"]
        user.registration_number = request.POST["registration_number"]
        user.save()
        return redirect("user_list")
    return render(request, "users/user_form.html", {"user": user})

def user_delete(request, pk):
    user = get_object_or_404(userinfo, pk=pk)
    if request.method == "POST":
        user.delete()
        return redirect("user_list")
    return render(request, "users/user_confirm_delete.html", {"user": user})