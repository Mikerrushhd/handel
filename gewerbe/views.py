from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.

def api_test(request):
    beispiel_firma = {
        "id": 1,
        "name": "Nightale GmbH",
        "status": "aktiv",
    }
    return JsonResponse(beispiel_firma)