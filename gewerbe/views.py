from django.shortcuts import render
from django.http import JsonResponse
from . import storage # Unsere Variablen und Funktionen aus der storage.py

# Create your views here.

# --- Zu Testzwecken, kann eigentlich weg.

def api_test(request):
    beispiel_firma = {
        "id": 1,
        "name": "Nightale GmbH",
        "status": "aktiv",
    }
    return JsonResponse(beispiel_firma)

# ---

def api_unternehmen_liste(request):
    daten = storage.lade_alle()
    return JsonResponse(daten, safe=False)


def api_unternehmen_detail(request, gewerbe_id):
    daten = storage.lade_alle()
    for firma in daten:
        if firma["id"] == gewerbe_id:
            return JsonResponse(firma)
    return JsonResponse({"fehler": "Unternehmen nicht gefunden"}, status=404)