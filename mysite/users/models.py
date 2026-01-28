from django.db import models
from django.contrib.auth.models import AbstractUser


class UserProfile(AbstractUser):
    bio = models.TextField()
    image = models.ImageField(upload_to='profile_image/', null=True, blank=True)
    website = models.URLField(null=True, blank=True)
    GENDER = (
        ('male', 'male'),
        ('female', 'female'),
        ('other', 'other')

    )
    gender = models.CharField(max_length=10, choices=GENDER)

    def __str__(self):
        return str(self.username)

