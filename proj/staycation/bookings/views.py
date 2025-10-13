from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from .forms import EmailOrUsernameLoginForm, SignUpForm


@login_required
def book_room1(request):
    if request.method == "POST":
        check_in = request.POST.get("check_in")
        check_out = request.POST.get("check_out")
        guests = request.POST.get("guests")
        unit_name = request.POST.get("unit_name", "Villa Resort")
        location = request.POST.get("location", "Indang, Cavite")

        # --- Basic validation
        if not (check_in and check_out and guests):
            messages.error(request, "Please fill in all booking details.")
            return redirect("book_room1")

        # --- Send confirmation emails
        user_email = request.user.email
        owner_email = "staycationowner@gmail.com"  # 👈 change this to your real email

        subject_user = f"Booking Confirmation - {unit_name}"
        message_user = (
            f"Hello {request.user.username},\n\n"
            f"Thank you for booking with Staycation!\n\n"
            f"📍 Unit: {unit_name}\n"
            f"📅 Check-in: {check_in}\n"
            f"📅 Check-out: {check_out}\n"
            f"👥 Guests: {guests}\n"
            f"📍 Location: {location}\n\n"
            f"We look forward to hosting you!\n\n"
            f"- Staycation Team"
        )

        subject_owner = f"New Booking - {unit_name}"
        message_owner = (
            f"A new booking has been made!\n\n"
            f"👤 Guest: {request.user.username}\n"
            f"📧 Email: {user_email}\n"
            f"📍 Unit: {unit_name}\n"
            f"📅 Check-in: {check_in}\n"
            f"📅 Check-out: {check_out}\n"
            f"👥 Guests: {guests}\n"
            f"📍 Location: {location}"
        )

        try:
            send_mail(subject_user, message_user, settings.DEFAULT_FROM_EMAIL, [user_email])
            send_mail(subject_owner, message_owner, settings.DEFAULT_FROM_EMAIL, [owner_email])
            messages.success(request, "Booking successful! Confirmation sent to your email.")
        except Exception as e:
            messages.warning(request, f"Booking saved, but failed to send email: {e}")

        return redirect("book_room1")

    return render(request, 'bookings/book_room1.html')


@login_required
def book_room2(request):
    return render(request, 'bookings/book_room2.html')


@login_required
def book_room3(request):
    return render(request, 'bookings/book_room3.html')


def my_bookings(request):
    check_in = request.GET.get('check_in')
    check_out = request.GET.get('check_out')
    guests = request.GET.get('guests')

    unit_name = "Villa Resort"
    location = "Indang, Cavite"
    total_price = 4200

    context = {
        'unit_name': unit_name,
        'location': location,
        'check_in': check_in,
        'check_out': check_out,
        'guests': guests,
        'total_price': total_price,
    }
    return render(request, 'bookings/my_bookings.html', context)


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
