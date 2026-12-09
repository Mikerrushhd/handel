import json
import os
import time
from django.conf import settings
from django.shortcuts import render, redirect
import json
import os
import time
from django.conf import settings
from django.shortcuts import render, redirect
from django.http import HttpResponse


KITAS_DATEI = settings.BASE_DIR / "kitas.json"
SCHULEN_DATEI = settings.BASE_DIR / "schulen.json"


def portal(request):
    #username = request.session.get("username")
    return render (request, "handel_app/portal.html")

def gewerbe_dashboard(request):
    #username = request.session.get("username")
    return render (request, "handel_app/gewerbe_dashboard.html")

def dashboard_MA(request):
    #username = request.session.get("username")
    return render (request, "handel_app/dashboard_MA.html")

def dashboard_buerger(request):
    #username = request.session.get("username")
    return render (request, "handel_app/dashboard_buerger.html")

def gewerbe_uebersicht(request):
    #username = request.session.get("username")
    return render (request, "handel_app/gewerbe_uebersicht.html")

def gewerbe_anmelden(request):
    #username = request.session.get("username")
    return render (request, "handel_app/gewerbe_anmelden.html")

def kita(request):
    #username = request.session.get("username")

    with open(KITAS_DATEI, "r", encoding="utf-8") as f:
       alle_kitas = json.load(f)

    # Werte aus den Filterfeldern lesen
    name = request.GET.get("kitaname", "").strip().lower()
    mindestgehalt = request.GET.get("mindestgehalt", "")
    status = request.GET.get("status", "")

    gefilterte_kitas = alle_kitas

    if name:
        gefilterte_kitas = [k for k in gefilterte_kitas if name in k["name"].lower()]

    if mindestgehalt:
        gefilterte_kitas = [k for k in gefilterte_kitas if k["gehalt"] >= int(mindestgehalt)]

    if status:
        gefilterte_kitas = [k for k in gefilterte_kitas if k["status"] == status]

    return render(request, "handel_app/kita.html", {"kitas": gefilterte_kitas})

def schule(request):
    #username = request.session.get("username")
    
    with open(SCHULEN_DATEI, "r", encoding="utf-8") as f:
        alle_schulen = json.load(f)

    name = request.GET.get("schulname", "").strip().lower()
    mindestgehalt = request.GET.get("mindestgehalt", "")
    status = request.GET.get("status", "")

    gefilterte_schulen = alle_schulen

    if name:
        gefilterte_schulen = [s for s in gefilterte_schulen if name in s["name"].lower()]

    if mindestgehalt:
        gefilterte_schulen = [s for s in gefilterte_schulen if s["gehalt"] >= int(mindestgehalt)]

    if status:
        gefilterte_schulen = [s for s in gefilterte_schulen if s["status"] == status]

    return render(request, "handel_app/schule.html", {"schulen": gefilterte_schulen})
    

