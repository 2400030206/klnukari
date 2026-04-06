import datetime
import pytz
import requests
from django.contrib.auth.hashers import make_password, check_password

from django.shortcuts import render, redirect
from .forms import UserForm
from .models import useraccount

def projecthome(request):
    return render(request, 'adminapp/projecthome.html')

def signup(request):
    form = UserForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = form.save(commit=False)
        user.password = make_password(form.cleaned_data["password"])  # hashed
        user.save()
        return redirect("admin_home")

    return render(request, "adminapp/signup.html", {"form": form})

def printer(request):
    if request.method == "POST":
        username = request.POST.get('klu')
        a1 = {'klu': username}
    return render(request, 'adminapp/printer.html')

def timetable(request):
    return render(request, 'adminapp/timetable.html')

def time1(request):
    context = {}
    if request.method == "POST":
        klu = request.POST.get('klu')
        time1_tz = pytz.timezone('Asia/Kolkata')
        current_time = datetime.datetime.now(time1_tz)
        print("Current time: ", current_time)
        context = {'klu': klu, 'current_time': current_time}
    return render(request, 'adminapp/time1.html', context)



def weather(request):
    weather_data = {}
    error_message = ""
    if request.method == "POST":
        city = request.POST.get('city')
        api_key = "d24a18d39dcfe9daa275c4d50cea8da9"
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        try:
            response = requests.get(url, timeout=10).json()
        except requests.RequestException:
            response = {}
            error_message = "Unable to fetch weather data right now. Please try again."
        if "main" in response:
            weather_data = {
                "city": city,
                "temperature": response["main"]["temp"],
                "description": response["weather"][0]["description"],
                "humidity": response["main"]["humidity"]
            }
        else:
            error_message = "Wrong Input / No City Found"
    return render(request, "adminapp/weather.html", {
        "weather": weather_data,
        "error": error_message
    })



def login(request):
    # keep compatibility if urls.py points here
    return login_view(request)

def login_view(request):
    if request.method == "POST":
        email = (request.POST.get("email") or request.POST.get("mail") or "").strip()
        raw_password = request.POST.get("password", "")

        if not email or not raw_password:
            return render(request, "adminapp/login.html", {"error": "Email and password are required."})

        try:
            user = useraccount.objects.get(email__iexact=email)
        except useraccount.DoesNotExist:
            return render(request, "adminapp/login.html", {"error": "User does not exist"})

        if check_password(raw_password, user.password):
            request.session["user_email"] = user.email
            request.session["user_name"] = user.firstname
            return redirect("admin_home")

        # fallback: old plaintext rows (optional)
        if user.password == raw_password:
            user.password = make_password(raw_password)
            user.save(update_fields=["password"])
            request.session["user_email"] = user.email
            request.session["user_name"] = user.firstname
            return redirect("admin_home")

        return render(request, "adminapp/login.html", {"error": "Wrong Password"})

    return render(request, "adminapp/login.html")


def logout(request):
    request.session.flush()
    return redirect('admin_home')


def profile(request):
    return redirect('admin_home')