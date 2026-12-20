
# Asistente Académico Cordobés

Asistente personal para gestionar materias, notas y promedios mediante lenguaje natural, con respuestas en dialecto cordobés.

## Tecnologías
- **Backend:** Python 3.12, FastAPI
- **IA:** Google GenAI SDK (`google-genai`) con *function calling*
- **Persistencia:** JSON (`notas.json`)
- **Frontend:** HTML, CSS y JavaScript (interfaz de chat y panel lateral en tiempo real)

## Estructura del proyecto
- `notas_db.py`: lógica CRUD de materias, validación de notas (1-10) y persistencia en JSON.
- `api.py`: servidor FastAPI con endpoints `POST /chat` y `GET /materias`, configuración de CORS.
- `index.html`: interfaz web con chat y panel de materias/promedio sincronizado en vivo.

## Cómo correrlo localmente
1. Clonar el repositorio y entrar a la carpeta.
2. Crear y activar el entorno virtual:
   ```bash
   python3 -m venv venv
   source venv/bin/activate