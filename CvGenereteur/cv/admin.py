from django.contrib import admin
from .models import CV, PersonalInformation, Education, Experience, Skill, Language, Interest

admin.site.register(CV)
admin.site.register(PersonalInformation)
admin.site.register(Education)
admin.site.register(Experience)
admin.site.register(Skill)
admin.site.register(Language)
admin.site.register(Interest)
