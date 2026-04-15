from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .models import Account, User

def index(request):
    account_id = request.session.get('account_id')
    if not account_id:
        return redirect('accounts:login')
    return render(request, 'accounts/index.html')

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            account = Account.objects.get(email=email)
            if check_password(password, account.password):
                # Session sécurisée
                request.session['account_id'] = account.id
                request.session['role'] = account.role
                return redirect('accounts:index')
            else:
                messages.error(request, 'Mot de passe incorrect.')
        except Account.DoesNotExist:
            messages.error(request, 'Aucun compte trouvé avec cet email.')
            
    return render(request, 'accounts/login.html')

def register_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        
        if password != password_confirm:
            messages.error(request, 'Les mots de passe ne correspondent pas.')
            return render(request, 'accounts/register.html')
            
        if Account.objects.filter(email=email).exists():
            messages.error(request, 'Cet email est déjà utilisé.')
            return render(request, 'accounts/register.html')
            
        # Création du compte avec mot de passe hashé
        hashed_pw = make_password(password)
        account = Account.objects.create(email=email, password=hashed_pw)
        
        # On peut aussi le lier au proxy User
        User.objects.filter(id=account.id).update() # Ensures it's tracked if needed
        
        messages.success(request, 'Compte créé avec succès ! Connectez-vous.')
        return redirect('accounts:login')
        
    return render(request, 'accounts/register.html')

def logout_view(request):
    request.session.flush()
    return redirect('accounts:login')
