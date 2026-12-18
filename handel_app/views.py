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
import requests


KITAS_DATEI = settings.BASE_DIR / "kitas.json"
SCHULEN_DATEI = settings.BASE_DIR / "schulen.json"
STRASSEN_API = "http://[2001:7c0:2321:0:f816:4eff:fe05:d1be]:8000/api/strassen/"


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

def synchronisiere_kita():

    try:
        response = requests.get(STRASSEN_API, timeout=5)
        response.raise_for_status()
        strassen = response.json()

        if not isinstance(strassen, list):
            return False

        for strasse in strassen:
            if "strassenId" not in strasse or "name" not in strasse:
                return False

    except (requests.RequestException, ValueError):
        return False

    with open(KITAS_DATEI, "r", encoding="utf-8") as f:
        alle_kitas = json.load(f)

    aktuelle_ids = {
        strasse["strassenId"]
        for strasse in strassen
    }

    vorhandene_ids = {
        kita["strassenId"]
        for kita in alle_kitas
        if "strassenId" in kita
    }

    geaendert = False

    # Status bestehender Kitas aktualisieren

    for kita in alle_kitas:

        if "strassenId" not in kita:
            continue

        if kita["strassenId"] in aktuelle_ids:
            neuer_status = "Aktiv"
        else:
            neuer_status = "Inaktiv"

        if kita["status"] != neuer_status:
            kita["status"] = neuer_status
            geaendert = True

    # Neue Kitas erstellen

    for strasse in strassen:

        strassen_id = strasse["strassenId"]

        if strassen_id not in vorhandene_ids:

            neue_kita = {
                "strassenId": strassen_id,
                "name": "Kita " + strasse["name"],
                "gehalt": 2200,
                "status": "Aktiv"
            }

            alle_kitas.append(neue_kita)
            vorhandene_ids.add(strassen_id)
            geaendert = True

    # Aenderungen speichern

    if geaendert:
        with open(KITAS_DATEI, "w", encoding="utf-8") as f:
            json.dump(alle_kitas, f, ensure_ascii=False, indent=4)

    return True


def kita(request):
    #username = request.session.get("username")

    synchronisiere_kita()

    with open(KITAS_DATEI, "r", encoding="utf-8") as f:
       alle_kitas = json.load(f)

    return render(request, "handel_app/kita.html", {"kitas": alle_kitas})

def kita_bewerben(request, strassen_id):
    if request.method != "POST":
        return redirect("kita")

    with open(KITAS_DATEI, "r", encoding="utf-8") as f:
        alle_kitas = json.load(f)

    for k in alle_kitas:
        if k["strassenId"] == strassen_id:
            k["mitarbeiter"] = k.get("mitarbeiter", 0) + 1
            break

    with open(KITAS_DATEI, "w", encoding="utf-8") as f:
        json.dump(alle_kitas, f, ensure_ascii=False, indent=4)

    return redirect("kita")

def synchronisiere_schulen():

    try:
        response = requests.get(STRASSEN_API, timeout=5)
        response.raise_for_status()
        strassen = response.json()

        if not isinstance(strassen, list):
            return False

        for strasse in strassen:
            if "strassenId" not in strasse or "name" not in strasse:
                return False

    except (requests.RequestException, ValueError):
        return False

    with open(SCHULEN_DATEI, "r", encoding="utf-8") as f:
        alle_schulen = json.load(f)

    aktuelle_ids = {
        strasse["strassenId"]
        for strasse in strassen
    }

    vorhandene_ids = {
        schule["strassenId"]
        for schule in alle_schulen
        if "strassenId" in schule
    }

    geaendert = False

    # Status bestehender Schulen aktualisieren

    for schule in alle_schulen:

        if "strassenId" not in schule:
            continue

        if schule["strassenId"] in aktuelle_ids:
            neuer_status = "Aktiv"
        else:
            neuer_status = "Inaktiv"

        if schule["status"] != neuer_status:
            schule["status"] = neuer_status
            geaendert = True

    # Neue Schulen erstellen

    for strasse in strassen:

        strassen_id = strasse["strassenId"]

        if strassen_id not in vorhandene_ids:

            neue_schule = {
                "strassenId": strassen_id,
                "name": "Schule " + strasse["name"],
                "gehalt": 2200,
                "status": "Aktiv"
            }

            alle_schulen.append(neue_schule)
            vorhandene_ids.add(strassen_id)
            geaendert = True

    # Aenderungen speichern

    if geaendert:
        with open(SCHULEN_DATEI, "w", encoding="utf-8") as f:
            json.dump(alle_schulen, f, ensure_ascii=False, indent=4)

    return True

def schule(request):
    #username = request.session.get("username")

    synchronisiere_schulen()
    
    with open(SCHULEN_DATEI, "r", encoding="utf-8") as f:
        alle_schulen = json.load(f)

    return render(request, "handel_app/schule.html", {"schulen": alle_schulen})
    
def schule_bewerben(request, strassen_id):
    if request.method != "POST":
        return redirect("schule")

    with open(SCHULEN_DATEI, "r", encoding="utf-8") as f:
        alle_schulen = json.load(f)

    for s in alle_schulen:
        if s["strassenId"] == strassen_id:
            s["mitarbeiter"] = s.get("mitarbeiter", 0) + 1
            break

    with open(SCHULEN_DATEI, "w", encoding="utf-8") as f:
        json.dump(alle_schulen, f, ensure_ascii=False, indent=4)

    return redirect("schule")