from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Wymowka
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def index(request):
    return render(request, 'WymowkiStudenckie/index.html')

def DodajWymowke(request):
    if request.method == "POST":
        if not request.user.is_authenticated:
            return render(request, "WymowkiStudenckie/dodaj_wymowke.html")
        tresc_wymowki = request.POST.get("tresc-wymowki")

        Wymowka.objects.create(
            Tresc = tresc_wymowki,
            Ocena = 0,
            IloscOcen = 0,
            Autor = request.user
        )
        redirect("index")
        

    return render(request, "WymowkiStudenckie/dodaj_wymowke.html")

def Ranking(request):
    return render(request, "WymowkiStudenckie/ranking.html")

def logowanie(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username = username,
            password = password
        )

        if user is not None:
            login(request, user)
            return redirect("profil")

    return render(request, "WymowkiStudenckie/logowanie.html")

def rejestracja(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        # Sprawdza czy hasła są takie same
        if password1 != password2:
            return render(request, "WymowkiStudenckie/rejestracja.html")

        # Sprawdza czy konto z takim e-mailem istnieje
        if User.objects.filter(email=email).exists():
            return render(request, "WymowkiStudenckie/rejestracja.html")

        # Sprawdza czy konto z tą nazwą użytkownika istnieje
        if User.objects.filter(username=username).exists():
            return render(request, "WymowkiStudenckie/rejestracja.html")
        
        user = User.objects.create_user(
            username = username,
            email = email,
            password = password1
        )

        return redirect("logowanie")

        

    return render(request, "WymowkiStudenckie/rejestracja.html")

def profil(request):
    if request.method == "POST":
        logout(request)
        return redirect("logowanie")

    return render(request, "WymowkiStudenckie/profil.html")

@login_required
def moje_wymowki(request):
    wymowki = Wymowka.objects.filter(Autor=request.user)

    return render(request, 'WymowkiStudenckie/moje_wymowki.html', {"wymowkas": wymowki})