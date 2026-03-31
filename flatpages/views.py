from django.shortcuts import render


def home(request):
    return render(request, 'templates/static_handler.html')

# Для проверки static_handler.html:
# def home(request):
#     return render(request, 'templates/static_handler.html')