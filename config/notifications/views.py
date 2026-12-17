from django.shortcuts import render

def notif_list(request):
    return render(request, 'notifications/notif_list.html', {'notifications': []})
