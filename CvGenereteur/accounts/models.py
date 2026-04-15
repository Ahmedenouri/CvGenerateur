from django.db import models
from django.contrib.auth.models import AbstractUser

class Role(models.TextChoices):
    USER = 'USER', 'User'
    ADMIN = 'ADMIN', 'Admin'

class Account(models.Model):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    role = models.CharField(max_length=10, choices=Role.choices, default=Role.USER)
    created_at = models.DateTimeField(auto_now_add=True)

    def login(self):
        pass

    def logout(self):
        pass

class Guest(Account):
    class Meta:
        proxy = True

    def viewTemplates(self):
        pass

    def register(self):
        pass

class UserManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(role=Role.USER)

class User(Account):
    objects = UserManager()

    class Meta:
        proxy = True

    def resetPassword(self):
        pass

    def deleteAccount(self):
        pass


class AdminManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(role=Role.ADMIN)

class Admin(Account):
    objects = AdminManager()

    class Meta:
        proxy = True

    def manageUsers(self):
        pass

    def manageTemplates(self):
        pass

    def viewStats(self):
        pass
