from django.shortcuts import render

def home(request):
    return render(request, 'tasks/diary.html')

def diary(request):
    return render(request, 'tasks/diary.html')

def shop(request):
    return render(request, 'tasks/shop.html')