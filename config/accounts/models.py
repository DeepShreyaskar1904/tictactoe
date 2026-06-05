from django.db import models
from django.contrib.auth.models import User

class EmailOTP(models.Model):

    username = models.CharField(
        max_length=100
    )

    email = models.EmailField()

    password = models.CharField(
        max_length=255
    )

    otp = models.CharField(
        max_length=6
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.email


class UserProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    profile_image = models.ImageField(
        upload_to='profiles/',
        default='profiles/default.png'
    )

    dark_mode = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.user.username