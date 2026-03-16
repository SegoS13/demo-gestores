# Deploy en Render

## 1. Crear cuenta

- Web oficial: https://render.com/
- Registro: https://dashboard.render.com/register

## 2. Subir el proyecto a GitHub

- Crea un repositorio nuevo
- Sube este proyecto completo

## 3. Crear el servicio en Render

- Entra a Render
- `New +`
- `Blueprint` si quieres usar `render.yaml`
- O `Web Service` si prefieres configurarlo manualmente

## 4. Variables de entorno necesarias

- `SECRET_KEY`
- `DEBUG=False`
- `GOOGLE_MAPS_API_KEY=tu_api_key`

Si usas `render.yaml`, `SECRET_KEY` se genera sola.

## 5. Comandos ya preparados

- Build: `bash build.sh`
- Start: `gunicorn demo_gestores.wsgi:application`

## 6. Nota importante

Este proyecto usa SQLite. Para portfolio funciona, pero en Render free la data puede no ser persistente a largo plazo. Si luego quieres algo mas serio, conviene moverlo a PostgreSQL.
