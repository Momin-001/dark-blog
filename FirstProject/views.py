from django.shortcuts import render

def Homepage(request):
    return render(request, 'Home.html')

def About(request):
    return render(request, 'About.html')
