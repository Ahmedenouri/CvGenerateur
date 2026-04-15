from django.contrib import admin
from .models import Account, Guest, User, Admin

admin.site.register(Account)
admin.site.register(Guest)
admin.site.register(User)
admin.site.register(Admin)
