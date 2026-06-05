from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib import messages
import random
from django.core.mail import send_mail
from .models import EmailOTP
from .forms import RegisterForm
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout

from django.shortcuts import redirect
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
def user_login(request):

    if request.method == "POST":

        username_or_email = request.POST.get(
            "username"
        )

        password = request.POST.get(
            "password"
        )

        user = None

        # Email login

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

        else:

            user = authenticate(
                request,
                username=username_or_email,
                password=password
            )

        if user:

            login(
                request,
                user
            )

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