from django.conf import settings
from django.db import models

class CV(models.Model):
    creation_date = models.DateTimeField(auto_now_add=True)
    last_update = models.DateTimeField(auto_now=True)
    
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='cv')
    template = models.ForeignKey('templates_app.CVTemplate', on_delete=models.SET_NULL, null=True, related_name='generator_cvs')
    
    def generatePDF(self):
        pass
        
    def updateData(self):
        pass

class PersonalInformation(models.Model):
    cv = models.OneToOneField(CV, on_delete=models.CASCADE, related_name='personal_info')
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birth_date = models.DateField()
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    linkedin = models.URLField(max_length=255, blank=True, null=True)
    photo_path = models.CharField(max_length=500, blank=True, null=True)

class Education(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name='educations')
    
    degree = models.CharField(max_length=255)
    school = models.CharField(max_length=255)
    graduation_year = models.IntegerField()
    mention = models.CharField(max_length=100, blank=True, null=True)

class Experience(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name='experiences')
    
    position = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    description = models.TextField()

class SkillLevel(models.TextChoices):
    DEBUTANT = 'DEBUTANT', 'Débutant'
    INTERMEDIAIRE = 'INTERMEDIAIRE', 'Intermédiaire'
    EXPERT = 'EXPERT', 'Expert'

class Skill(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name='skills')
    
    name = models.CharField(max_length=100)
    level = models.CharField(max_length=20, choices=SkillLevel.choices)

class LanguageLevel(models.TextChoices):
    A1 = 'A1', 'A1'
    A2 = 'A2', 'A2'
    B1 = 'B1', 'B1'
    B2 = 'B2', 'B2'
    C1 = 'C1', 'C1'
    C2 = 'C2', 'C2'

class Language(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name='languages')
    
    name = models.CharField(max_length=100)
    level = models.CharField(max_length=2, choices=LanguageLevel.choices)

class Interest(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name='interests')
    
    label = models.CharField(max_length=255)
