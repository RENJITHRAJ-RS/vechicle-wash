from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Wash
from django.db.models import Sum

# ---------------- LOGIN ----------------
def login_view(request):
    error = None

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username == "employee" and password == "123":
            request.session["role"] = "employee"
            return redirect("employee")

        elif username == "admin" and password == "123":
            request.session["role"] = "admin"
            return redirect("admin")

        else:
            error = "Invalid username or password"

    return render(request, "login.html", {"error": error})


# ---------------- EMPLOYEE ----------------
def employee(request):
    if request.session.get("role") != "employee":
        return redirect("login")

    if request.method == "POST":
        vehicle = request.POST.get("vehicle")
        rate = 150 if vehicle == "Bike" else 400

        Wash.objects.create(vehicle=vehicle, rate=rate)

        messages.success(request, f"{vehicle} added successfully!")
        return redirect("employee")

    return render(request, "employee.html")


# ---------------- ADMIN ----------------
def admin_dashboard(request):
    if request.session.get("role") != "admin":
        return redirect("login")

    washes = Wash.objects.all()

    vehicle = request.GET.get("vehicle")
    date = request.GET.get("date")

    if vehicle:
        washes = washes.filter(vehicle=vehicle)

    if date:
        washes = washes.filter(date=date)

    bike_count = Wash.objects.filter(vehicle="Bike").count()
    car_count = Wash.objects.filter(vehicle="Car").count()

    total_earnings = Wash.objects.aggregate(total=Sum("rate"))["total"] or 0

    return render(request, "admin.html", {
        "washes": washes,
        "bike_count": bike_count,
        "car_count": car_count,
        "total_earnings": total_earnings,
    })


# ---------------- LOGOUT ----------------
def logout_view(request):
    request.session.flush()
    return redirect("login")