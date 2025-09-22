from django.shortcuts import render, redirect
from django.http import HttpResponse

from .forms import FileForm

# Create your views here.
from .models import *

def home(request):
    return render(request, 'company_storage/dashboard.html')

def user(request):
    return render(request, 'company_storage/user.html')

def files(request):
    files = File.objects.all()

    return render(request, 'company_storage/files.html', {'files':files})

def updateFile(request, pk):
    form = FileForm()
    if request.method == 'POST':
        form = FileForm(request.POST)
        if  form.is_valid():
            form.save
            return redirect('/')
    context = {'form':form}
    return render(request, 'company_storage/file_form.html', context)