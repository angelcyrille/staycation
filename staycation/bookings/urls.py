from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("gallery/", views.gallery, name="gallery"),
    path("contact/", views.contact, name="contact"),
    path('login/', views.login_signup_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('my_bookings/', views.my_bookings, name='my_bookings'),
    path('book_room1/', views.book_room1, name='book_room1'),
    path('book_room2/', views.book_room2, name='book_room2'),
    path('book_room3/', views.book_room3, name='book_room3'),

    # Password reset
    path('password_reset/', auth_views.PasswordResetView.as_view(template_name='bookings/password_reset.html'), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='bookings/password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='bookings/password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='bookings/password_reset_complete.html'), name='password_reset_complete'),
]
