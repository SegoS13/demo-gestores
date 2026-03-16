from django.urls import path

from .views import (
    clients_view,
    dashboard,
    geomarks_view,
    gestores_info,
    metrics_dashboard,
    recorrido_view,
    simulation_feed,
)

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('dashboard/', metrics_dashboard, name='metrics-dashboard'),
    path('geomarcas/', geomarks_view, name='geomarks'),
    path('info-gestores/', gestores_info, name='gestores-info'),
    path('clientes/', clients_view, name='clients'),
    path('recorrido/', recorrido_view, name='recorrido'),
    path('api/simulacion/', simulation_feed, name='simulation-feed'),
]
