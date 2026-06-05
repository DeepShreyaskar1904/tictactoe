from django.db import models
from django.contrib.auth.models import User

class GameHistory(models.Model):

    RESULT_CHOICES = (
        ('WIN', 'WIN'),
        ('LOSS', 'LOSS'),
        ('DRAW', 'DRAW'),
    )

    MODE_CHOICES = (
        ('FRIEND', 'FRIEND'),
        ('COMPUTER', 'COMPUTER'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    mode = models.CharField(
        max_length=20,
        choices=MODE_CHOICES
    )

    result = models.CharField(
        max_length=10,
        choices=RESULT_CHOICES
    )

    played_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.result}"