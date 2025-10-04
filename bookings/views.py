from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import EmailOrUsernameLoginForm, SignUpForm


@login_required
def my_bookings(request):
    return render(request, "bookings/my_bookings.html")


def home(request):
    return render(request, "bookings/home.html")


def gallery(request):
    return render(request, "bookings/gallery.html")


def contact(request):
    return render(request, "bookings/contact.html")


def login_signup_view(request):
    login_form = EmailOrUsernameLoginForm()
    signup_form = SignUpForm()

    if request.method == "POST":
        # LOGIN
        if "login" in request.POST:
            login_form = EmailOrUsernameLoginForm(request.POST)
            if login_form.is_valid():
                user = login_form.get_user()
                if user:
                    login(request, user)
                    
                    return redirect("home")
                else:
                    messages.error(request, "Invalid username/email or password.")
            else:
                messages.error(request, "Invalid username/email or password.")

        # SIGNUP
        elif "signup" in request.POST:
            signup_form = SignUpForm(request.POST)
            if signup_form.is_valid():
                user = signup_form.save()
                login(request, user)
                messages.success(request, "Account created successfully! You are now logged in.")
                return redirect("home")
            else:
                # Show errors for signup
                for field, errors in signup_form.errors.items():
                    for error in errors:
                        messages.error(request, f"{field}: {error}")

    return render(request, "bookings/login.html", {
        "login_form": login_form,
        "signup_form": signup_form,
    })


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("login")
