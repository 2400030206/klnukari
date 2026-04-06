from django.shortcuts import render, redirect
from .models import JobseekerProject
from .forms import ProfileForm

# Create your views here.
def jobseekerproject(request):
    return render(request, 'jobseekerapp/jobseekerproject.html')

def profilelist(request):
    profiles = JobseekerProject.objects.all()
    return render(request, 'jobseekerapp/profilelist.html', {'profiles': profiles})

def addprofile(request):
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('profilelist')
    else:
        form = ProfileForm()
    return render(request, 'jobseekerapp/addprofile.html', {'form': form})