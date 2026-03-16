from __future__ import annotations

from random import Random

from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.utils import timezone


CITY_ADDRESSES = {
    "Guayaquil": "Av. Francisco de Orellana y Plaza Dañin, Guayaquil",
    "Duran": "Av. Nicolas Lapentti y Loja, Duran",
    "Samborondon": "Av. Samborondon km 4.5, Samborondon",
    "Milagro": "Av. 17 de Septiembre y Garcia Moreno, Milagro",
    "Babahoyo": "Av. 5 de Junio y General Barona, Babahoyo",
    "Manta": "Av. Malecon y calle 12, Manta",
    "Portoviejo": "Av. Manabi y America, Portoviejo",
    "Quito": "Av. Naciones Unidas y Republica de El Salvador, Quito",
    "Latacunga": "Av. Amazonas y Quito, Latacunga",
    "Ambato": "Av. Cevallos y Montalvo, Ambato",
    "Riobamba": "Av. Daniel Leon Borja y Duchicela, Riobamba",
    "Cuenca": "Av. Solano y 12 de Abril, Cuenca",
}

CITY_COORDINATES = {
    "Guayaquil": {"lat": -2.170998, "lng": -79.922359},
    "Duran": {"lat": -2.189412, "lng": -79.831611},
    "Samborondon": {"lat": -1.962151, "lng": -79.870938},
    "Milagro": {"lat": -2.134042, "lng": -79.594154},
    "Babahoyo": {"lat": -1.801927, "lng": -79.534645},
    "Manta": {"lat": -0.967653, "lng": -80.70891},
    "Portoviejo": {"lat": -1.054581, "lng": -80.454453},
    "Quito": {"lat": -0.180653, "lng": -78.467834},
    "Latacunga": {"lat": -0.933205, "lng": -78.61554},
    "Ambato": {"lat": -1.248411, "lng": -78.616135},
    "Riobamba": {"lat": -1.66355, "lng": -78.6546},
    "Cuenca": {"lat": -2.900129, "lng": -79.005896},
}

GEOMARKS = [
    {
        "id": "geo-01",
        "name": "Zona Roja Norte",
        "type": "Riesgo",
        "color": "#e74c3c",
        "paths": [
            {"lat": -0.984, "lng": -78.72},
            {"lat": -0.512, "lng": -78.59},
            {"lat": -0.345, "lng": -78.22},
            {"lat": -0.716, "lng": -77.96},
            {"lat": -1.085, "lng": -78.24},
        ],
    },
    {
        "id": "geo-02",
        "name": "Zona Comercial Costa",
        "type": "Cobertura",
        "color": "#5a72ff",
        "paths": [
            {"lat": -2.42, "lng": -80.19},
            {"lat": -1.86, "lng": -80.08},
            {"lat": -1.65, "lng": -79.63},
            {"lat": -2.07, "lng": -79.42},
            {"lat": -2.48, "lng": -79.62},
        ],
    },
    {
        "id": "geo-03",
        "name": "Zona Estrategica Sierra Centro",
        "type": "Estrategica",
        "color": "#28b67a",
        "paths": [
            {"lat": -1.79, "lng": -78.82},
            {"lat": -1.16, "lng": -78.85},
            {"lat": -0.98, "lng": -78.38},
            {"lat": -1.41, "lng": -78.12},
            {"lat": -1.92, "lng": -78.39},
        ],
    },
]

CLIENT_BLUEPRINTS = [
    {"id": "cli-01", "name": "Maria Jose Zambrano", "city": "Guayaquil", "housing": "Propia", "segment": "Microcredito", "advisor": "Ariel Cevallos"},
    {"id": "cli-02", "name": "Luis Fernando Ponce", "city": "Duran", "housing": "Arrienda", "segment": "Consumo", "advisor": "Fernanda Alcivar"},
    {"id": "cli-03", "name": "Karen Villamar", "city": "Milagro", "housing": "Propia", "segment": "Refinanciamiento", "advisor": "Bianca Romero"},
    {"id": "cli-04", "name": "Oscar Chila", "city": "Babahoyo", "housing": "Arrienda", "segment": "Pymes", "advisor": "Ivan Choez"},
    {"id": "cli-05", "name": "Rocio Maldonado", "city": "Quito", "housing": "Propia", "segment": "Pymes", "advisor": "Josselyn Navarrete"},
    {"id": "cli-06", "name": "Pedro Cedeño", "city": "Manta", "housing": "Arrienda", "segment": "Microcredito", "advisor": "Gabriel Moreira"},
    {"id": "cli-07", "name": "Andrea Choez", "city": "Portoviejo", "housing": "Propia", "segment": "Consumo", "advisor": "Daniela Mite"},
    {"id": "cli-08", "name": "Gina Llumiquinga", "city": "Ambato", "housing": "Arrienda", "segment": "Recuperacion", "advisor": "Helen Paredes"},
    {"id": "cli-09", "name": "Carlos Yagual", "city": "Riobamba", "housing": "Propia", "segment": "Cobertura", "advisor": "Cristian Velasco"},
    {"id": "cli-10", "name": "Monica Cabrera", "city": "Cuenca", "housing": "Arrienda", "segment": "Recuperacion", "advisor": "Esteban Zamora"},
    {"id": "cli-11", "name": "Javier Mera", "city": "Samborondon", "housing": "Propia", "segment": "Preferente", "advisor": "Ariel Cevallos"},
    {"id": "cli-12", "name": "Daniela Vera", "city": "Latacunga", "housing": "Arrienda", "segment": "Microcredito", "advisor": "Helen Paredes"},
]

AGENT_BLUEPRINTS = [
    {"id": "gst-01", "name": "Ariel Cevallos", "user_code": "0948123401", "group": "Cobranza Elite", "supervisor": "Andrea Montalvo", "risk_zone": False, "app_version": "2.1.0", "base_status": "online", "route": ["Guayaquil", "Samborondon", "Babahoyo", "Quito"]},
    {"id": "gst-02", "name": "Bianca Romero", "user_code": "0991123402", "group": "Microcredito Norte", "supervisor": "Carlos Quevedo", "risk_zone": True, "app_version": "2.0.8", "base_status": "mixed", "route": ["Duran", "Milagro", "Babahoyo", "Latacunga", "Quito"]},
    {"id": "gst-03", "name": "Cristian Velasco", "user_code": "0977123403", "group": "Expansion Pymes", "supervisor": "Andrea Montalvo", "risk_zone": False, "app_version": "2.1.3", "base_status": "online", "route": ["Latacunga", "Ambato", "Riobamba", "Cuenca"]},
    {"id": "gst-04", "name": "Daniela Mite", "user_code": "0932123404", "group": "Cobertura Manabi", "supervisor": "Diana Loor", "risk_zone": False, "app_version": "2.1.1", "base_status": "online", "route": ["Manta", "Portoviejo", "Babahoyo", "Guayaquil"]},
    {"id": "gst-05", "name": "Esteban Zamora", "user_code": "0956123405", "group": "Ruta Sierra Sur", "supervisor": "Diana Loor", "risk_zone": False, "app_version": "2.0.9", "base_status": "online", "route": ["Cuenca", "Riobamba", "Ambato", "Quito"]},
    {"id": "gst-06", "name": "Fernanda Alcivar", "user_code": "0926123406", "group": "Campo Preferente", "supervisor": "Andrea Montalvo", "risk_zone": True, "app_version": "2.0.7", "base_status": "mixed", "route": ["Guayaquil", "Duran", "Milagro", "Babahoyo"]},
    {"id": "gst-07", "name": "Gabriel Moreira", "user_code": "0988123407", "group": "Supervision Costa", "supervisor": "Carlos Quevedo", "risk_zone": False, "app_version": "2.1.2", "base_status": "online", "route": ["Manta", "Portoviejo", "Guayaquil", "Samborondon"]},
    {"id": "gst-08", "name": "Helen Paredes", "user_code": "0919123408", "group": "Ruta Centro", "supervisor": "Diana Loor", "risk_zone": False, "app_version": "2.1.0", "base_status": "online", "route": ["Quito", "Latacunga", "Ambato", "Riobamba"]},
    {"id": "gst-09", "name": "Ivan Choez", "user_code": "0943123409", "group": "Recuperacion Sur", "supervisor": "Carlos Quevedo", "risk_zone": True, "app_version": "2.0.6", "base_status": "mixed", "route": ["Babahoyo", "Guayaquil", "Duran", "Samborondon"]},
    {"id": "gst-10", "name": "Josselyn Navarrete", "user_code": "0964123410", "group": "Cobertura Andina", "supervisor": "Andrea Montalvo", "risk_zone": False, "app_version": "2.1.4", "base_status": "online", "route": ["Quito", "Latacunga", "Riobamba", "Cuenca"]},
]


def _route_points(route_cities: list[str]) -> list[dict]:
    return [
        {"city": city, "coordinates": CITY_COORDINATES[city]}
        for city in route_cities
    ]


def _interpolate_city(point_a: dict, point_b: dict, progress: float) -> dict[str, float]:
    lat = point_a["coordinates"]["lat"] + (point_b["coordinates"]["lat"] - point_a["coordinates"]["lat"]) * progress
    lng = point_a["coordinates"]["lng"] + (point_b["coordinates"]["lng"] - point_a["coordinates"]["lng"]) * progress
    return {"lat": round(lat, 6), "lng": round(lng, 6)}


def _simulate_agent(blueprint: dict, now) -> dict:
    timestamp = int(now.timestamp())
    route = _route_points(blueprint["route"])
    segment_count = max(len(route) - 1, 1)
    cycle_length = segment_count * 20
    offset = sum(ord(char) for char in blueprint["id"])
    elapsed = (timestamp // 4 + offset) % cycle_length
    segment_index = min(elapsed // 20, segment_count - 1)
    segment_progress = (elapsed % 20) / 20

    current_point = route[segment_index]
    next_point = route[min(segment_index + 1, len(route) - 1)]
    coordinates = _interpolate_city(current_point, next_point, segment_progress)

    rng = Random(f"{blueprint['id']}-{timestamp // 30}")
    gps_active = blueprint["base_status"] == "online" or rng.random() > 0.24
    logged_in = gps_active and rng.random() > 0.12
    speed = round(17 + rng.random() * 40, 1) if gps_active else 0.0
    battery = max(24, min(96, 52 + int(rng.random() * 40) - (timestamp // 90 + offset) % 16))
    visits_done = 3 + ((timestamp // 60 + offset) % 9)
    visits_goal = visits_done + 3 + (offset % 5)
    current_city = next_point["city"] if segment_progress > 0.55 else current_point["city"]

    return {
        "id": blueprint["id"],
        "name": blueprint["name"],
        "user_code": blueprint["user_code"],
        "group": blueprint["group"],
        "supervisor": blueprint["supervisor"],
        "risk_zone": blueprint["risk_zone"],
        "app_version": blueprint["app_version"],
        "gps_active": gps_active,
        "logged_in": logged_in,
        "battery": battery,
        "speed_kmh": speed,
        "visits_done": visits_done,
        "visits_goal": visits_goal,
        "last_report": now.isoformat(),
        "current_city": current_city,
        "address": CITY_ADDRESSES[current_city],
        "coordinates": coordinates,
        "route_points": route,
    }


def _build_clients() -> list[dict]:
    clients = []
    for index, client in enumerate(CLIENT_BLUEPRINTS, start=1):
        clients.append(
            {
                "id": client["id"],
                "name": client["name"],
                "identification": f"09{index:08d}",
                "phone": f"09{70 + index}{index:07d}"[:10],
                "city": client["city"],
                "address": CITY_ADDRESSES[client["city"]],
                "housing": client["housing"],
                "segment": client["segment"],
                "advisor": client["advisor"],
                "visit_reason": "Seguimiento de cobranza" if index % 2 else "Actualizacion de datos",
                "visit_date": f"2026-03-{16 + (index % 7):02d}",
                "payment_score": 68 + (index * 3),
                "has_business": index % 3 != 0,
            }
        )
    return clients


def _build_dashboard_metrics(agents: list[dict], clients: list[dict]) -> dict:
    weekly_visits = sum(agent["visits_done"] for agent in agents) + 24
    weekly_goal = sum(agent["visits_goal"] for agent in agents) + 40
    km_week = round(sum(agent["speed_kmh"] for agent in agents) * 4.6, 1)
    supervisors = sorted({agent["supervisor"] for agent in agents})
    supervisor_rows = []
    for index, supervisor in enumerate(supervisors, start=1):
        supervisor_agents = [agent for agent in agents if agent["supervisor"] == supervisor]
        supervisor_rows.append(
            {
                "name": supervisor,
                "active_agents": sum(1 for agent in supervisor_agents if agent["gps_active"]),
                "weekly_visits": sum(agent["visits_done"] for agent in supervisor_agents) + (index * 5),
                "recovery_rate": 74 + (index * 6),
                "avg_speed": round(sum(agent["speed_kmh"] for agent in supervisor_agents) / max(len(supervisor_agents), 1), 1),
            }
        )

    city_rows = []
    for city in ["Guayaquil", "Quito", "Manta", "Babahoyo", "Cuenca"]:
        related_clients = [client for client in clients if client["city"] == city]
        city_rows.append(
            {
                "city": city,
                "scheduled": len(related_clients) + 2,
                "visited": len(related_clients) + 1,
                "pending": max(1, 5 - len(related_clients)),
            }
        )

    alerts = [
        {"title": "Bateria baja detectada", "detail": "2 gestores reportan bateria por debajo de 35% en ruta activa.", "level": "high"},
        {"title": "Meta diaria en riesgo", "detail": "La zona Sierra Centro tiene 4 visitas por debajo del ritmo esperado.", "level": "medium"},
        {"title": "Cobertura estable", "detail": "Costa mantiene 100% de gestores reportando en horario operativo.", "level": "low"},
    ]

    return {
        "weekly_visits": weekly_visits,
        "weekly_goal": weekly_goal,
        "km_week": km_week,
        "avg_battery": round(sum(agent["battery"] for agent in agents) / max(len(agents), 1)),
        "clients_scheduled": len(clients),
        "clients_visited": min(len(clients), weekly_visits // 2),
        "portfolio_balance": 184250,
        "collection_effectiveness": 87,
        "promises_to_pay": 29,
        "effective_contacts": 73,
        "avg_visit_time": 26,
        "new_geomarks": len(GEOMARKS),
        "weekly_series": [42, 51, 48, 57, 61, 54, 66],
        "distance_series": [88, 102, 96, 118, 134, 121, 147],
        "supervisors": supervisor_rows,
        "cities": city_rows,
        "alerts": alerts,
    }


def _build_snapshot() -> dict:
    now = timezone.localtime()
    agents = [_simulate_agent(blueprint, now) for blueprint in AGENT_BLUEPRINTS]
    summary = {
        "generated_at": now.isoformat(),
        "total_agents": len(agents),
        "active_agents": sum(1 for agent in agents if agent["gps_active"]),
        "moving_agents": sum(1 for agent in agents if agent["speed_kmh"] > 0),
        "logged_agents": sum(1 for agent in agents if agent["logged_in"]),
        "alert_agents": sum(1 for agent in agents if agent["risk_zone"] or agent["battery"] < 35),
        "coverage_percent": round((sum(1 for agent in agents if agent["speed_kmh"] > 0) / max(len(agents), 1)) * 100),
    }
    return {"summary": summary, "agents": agents}


def _base_context(active_nav: str) -> dict:
    snapshot = _build_snapshot()
    clients = _build_clients()
    return {
        "summary": snapshot["summary"],
        "agents": snapshot["agents"],
        "clients": clients,
        "dashboard_metrics": _build_dashboard_metrics(snapshot["agents"], clients),
        "geomarks": GEOMARKS,
        "google_maps_api_key": settings.GOOGLE_MAPS_API_KEY,
        "api_url": reverse("simulation-feed"),
        "active_nav": active_nav,
    }


def dashboard(request):
    return render(request, "dashboard.html", _base_context("dashboard"))


def geomarks_view(request):
    return render(request, "geomarks.html", _base_context("geomarks"))


def gestores_info(request):
    return render(request, "gestores_info.html", _base_context("gestores"))


def clients_view(request):
    return render(request, "clientes.html", _base_context("clientes"))


def recorrido_view(request):
    return render(request, "recorrido.html", _base_context("recorrido"))


def metrics_dashboard(request):
    return render(request, "metrics_dashboard.html", _base_context("metrics"))


def simulation_feed(request):
    return JsonResponse(_build_snapshot())
