from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
import random
from django.core.mail import send_mail
from .models import EmailOTP
from .forms import RegisterForm
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout
from .forms import EditProfileForm
from django.contrib import messages
from django.shortcuts import redirect
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.hashers import make_password
def register(request):

    if request.method == "POST":

        username = request.POST.get(
            "username"
        )

        email = request.POST.get(
            "email"
        )

        password = request.POST.get(
            "password"
        )

        if User.objects.filter(
            username=username
        ).exists():

            messages.error(
                request,
                "Username not available"
            )

            return redirect(
                'register'
            )

        if User.objects.filter(
            email=email
        ).exists():

            messages.error(
                request,
                "User already exists"
            )

            return redirect(
                'register'
            )

        otp = str(
            random.randint(
                100000,
                999999
            )
        )

        EmailOTP.objects.filter(
            email=email
        ).delete()

        EmailOTP.objects.create(

            username=username,

            email=email,

            password=password,

            otp=otp

        )

        send_mail(

            'OTP Verification',

            f'Your OTP is {otp}',

            None,

            [email]

        )

        request.session['email'] = email

        return redirect(
            'verify'
        )

    return render(
        request,
        'accounts/register.html'
    )

def verify_otp(request):

    email = request.session.get(
        'email'
    )

    if not email:

        return redirect(
            'register'
        )

    if request.method == "POST":

        entered_otp = request.POST.get(
            "otp"
        )

        otp_record = EmailOTP.objects.filter(
            email=email
        ).first()

        if otp_record:

            if entered_otp == otp_record.otp:

                User.objects.create_user(

                    username=otp_record.username,

                    email=otp_record.email,

                    password=otp_record.password

                )

                otp_record.delete()

                messages.success(

                    request,

                    "Registration Successful"

                )

                return redirect(
                    'login'
                )

            else:

                messages.error(
                    request,
                    "Invalid OTP"
                )

    return render(
        request,
        'accounts/verify.html'
    )
# def user_login(request):
#
#     if request.method == "POST":
#
#         username_or_email = request.POST.get(
#             "username"
#         )
#
#         password = request.POST.get(
#             "password"
#         )
#
#         user = None
#
#         # Email login
#
#         if '@' in username_or_email:
#
#             try:
#
#                 user_obj = User.objects.get(
#                     email=username_or_email
#                 )
#
#                 user = authenticate(
#                     request,
#                     username=user_obj.username,
#                     password=password
#                 )
#
#             except User.DoesNotExist:
#
#                 user = None
#
#         else:
#
#             user = authenticate(
#                 request,
#                 username=username_or_email,
#                 password=password
#             )
#
#         if user:
#
#             login(
#                 request,
#                 user
#             )
#
#             return redirect(
#                 'home'
#             )
#
#         messages.error(
#             request,
#             'Invalid Credentials'
#         )
#
#     return render(
#         request,
#         'accounts/login.html'
#     )
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render, redirect


def user_login(request):

    if request.method == "POST":

        username_or_email = request.POST.get(
            "username"
        )

        password = request.POST.get(
            "password"
        )

        user = None

        # Login with Email
        if '@' in username_or_email:

            try:

                user_obj = User.objects.get(
                    email=username_or_email
                )

                user = authenticate(
                    request,
                    username=user_obj.username,
                    password=password
                )

            except User.DoesNotExist:

                user = None

        # Login with Username
        else:

            user = authenticate(
                request,
                username=username_or_email,
                password=password
            )

        # Login Success
        if user:

            login(
                request,
                user
            )

            # SUPERUSER
            if user.is_superuser:

                return redirect(
                    'admin_dashboard'
                )

            # STAFF USER
            elif user.is_staff:

                return redirect(
                    'admin_dashboard'
                )

            # NORMAL USER
            else:

                return redirect(
                    'home'
                )

        messages.error(
            request,
            'Invalid Credentials'
        )

    return render(
        request,
        'accounts/login.html'
    )
def user_logout(request):

    logout(request)

    return redirect(
        'login'
    )
@login_required
def edit_profile(request):

    if request.method == "POST":

        form = EditProfileForm(

            request.POST,

            instance=request.user

        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Profile Updated Successfully"
            )

            return redirect("profile")

    else:

        form = EditProfileForm(
            instance=request.user
        )

    return render(

        request,

        "accounts/edit_profile.html",

        {

            "form": form

        }

    )
@login_required
def change_password(request):

    if request.method == "POST":

        form = PasswordChangeForm(

            request.user,

            request.POST

        )

        if form.is_valid():

            user = form.save()

            update_session_auth_hash(
                request,
                user
            )

            return redirect(
                "profile"
            )

    else:

        form = PasswordChangeForm(
            request.user
        )

    return render(

        request,

        "accounts/change_password.html",

        {

            "form": form

        }

    )

def forgot_password(request):

    if request.method == "POST":

        email = request.POST.get("email")

        try:

            user = User.objects.get(
                email=email
            )

        except User.DoesNotExist:

            messages.error(
                request,
                "Email Not Found"
            )

            return redirect(
                "forgot_password"
            )

        otp = str(
            random.randint(
                100000,
                999999
            )
        )

        EmailOTP.objects.filter(
            email=email
        ).delete()

        EmailOTP.objects.create(

            username=user.username,

            email=email,

            password="RESET",

            otp=otp

        )

        send_mail(

            "Password Reset OTP",

            f"Your OTP is {otp}",

            None,

            [email]

        )

        request.session[
            "reset_email"
        ] = email

        return redirect(
            "verify_reset_otp"
        )

    return render(

        request,

        "accounts/forgot_password.html"

    )
def verify_reset_otp(request):

    email = request.session.get(
        "reset_email"
    )

    if not email:

        return redirect(
            "forgot_password"
        )

    if request.method == "POST":

        entered_otp = request.POST.get(
            "otp"
        )

        otp_record = EmailOTP.objects.filter(
            email=email
        ).first()

        if otp_record and entered_otp == otp_record.otp:

            return redirect(
                "reset_password"
            )

        messages.error(
            request,
            "Invalid OTP"
        )

    return render(

        request,

        "accounts/verify_reset_otp.html"

    )

def reset_password(request):

    email = request.session.get(
        "reset_email"
    )

    if not email:

        return redirect(
            "forgot_password"
        )

    if request.method == "POST":

        password = request.POST.get(
            "password"
        )

        user = User.objects.get(
            email=email
        )

        user.set_password(
            password
        )

        user.save()

        EmailOTP.objects.filter(
            email=email
        ).delete()

        del request.session[
            "reset_email"
        ]

        messages.success(

            request,

            "Password Changed Successfully"

        )

        return redirect(
            "login"
        )

    return render(

        request,

        "accounts/reset_password.html"

    )
