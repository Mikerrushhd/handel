"""
URL configuration for handel project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from handel_app import views as app_views
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('portal/', app_views.portal, name='portal'),
    path('gewerbe_dashboard/', app_views.gewerbe_dashboard, name='gewerbe_dashboard'),
    path('dashboard_MA/', app_views.dashboard_MA, name='dashboard_MA'),
    path('dashboard_buerger/', app_views.dashboard_buerger, name='dashboard_buerger'),
    path('gewerbe_uebersicht/', app_views.gewerbe_uebersicht, name='gewerbe_uebersicht'),
    path('gewerbe_anmelden/', app_views.gewerbe_anmelden, name='gewerbe_anmelden'),
    path('kita/', app_views.kita, name='kita'),
    path("kita/bewerben/<str:strassen_id>/", app_views.kita_bewerben, name="kita_bewerben"),
    path('schule/', app_views.schule, name='schule'),
    path("schule/bewerben/<str:strassen_id>/", app_views.schule_bewerben, name="schule_bewerben"),
    
]

urlpatterns += staticfiles_urlpatterns()
