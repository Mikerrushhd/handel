from django.urls import path
from . import views # Aus dem selben Ordner also gewerbe mir die views,py datei geben.

urlpatterns = [
    path("api/test/", views.api_test),
    path("api/unternehmen/", views.api_unternehmen_liste),
    path("api/unternehmen/<int:gewerbe_id>/", views.api_unternehmen_detail),
]