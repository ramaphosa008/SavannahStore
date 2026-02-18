from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')

def images(request):
    return render(request, 'gallery.html')

def services(request):
    return render(request, 'services.html')