from django.shortcuts import render

def index(request):
    return render(request, 'core/index.html')

def one_page(request):
    return render(request, 'core/onePage.html')