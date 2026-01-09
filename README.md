# Ethics API - Mini Proyecto de API para Denuncias Éticas

*Autor:* Alexander Gutierrez  
*Fecha:* Enero 2026

## Descripción

Este proyecto es una *mini API desarrollada en Python/Django* que permite:

- Autenticación segura con *JWT*.
- Endpoint protegido /api/secure/ para pruebas de acceso.
- Endpoint /api/incident/analyze/ que simula un *análisis de denuncias éticas* con IA generativa (simulada).
- Respuesta en *JSON parseado* listo para ser consumido por una app móvil o web.
- Validación completa de datos usando *Django REST Framework Serializers*.

La API puede procesar denuncias, evaluar el riesgo y generar recomendaciones sobre cómo actuar frente a la situación.

---

## Tecnologías

- Python 3.9+
- Django 4.2
- Django REST Framework
- djangorestframework-simplejwt (JWT Authentication)
- IA generativa simulada (lógica interna)

---

## Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/TU_USUARIO/ethics_api.git
cd ethics_api
Crear entorno virtual:
Copiar código
Bash
python3 -m venv venv
source venv/bin/activate
Instalar dependencias:
Copiar código
Bash
pip install -r requirements.txt
Aplicar migraciones:
Copiar código
Bash
python manage.py migrate
Crear superusuario para el admin:
Copiar código
Bash
python manage.py createsuperuser
Ejecutar servidor local:
Copiar código
Bash
python manage.py runserver
Visita http://127.0.0.1:8000/ para ver el sitio y http://127.0.0.1:8000/admin/ para acceder al panel de administración.
Uso de la API
Obtener token JWT
Copiar código
Bash
curl -X POST http://127.0.0.1:8000/api/token/ \
-H "Content-Type: application/json" \
-d '{"username": "admin", "password": "1234"}'
Endpoint seguro
Copiar código
Bash
curl -X GET http://127.0.0.1:8000/api/secure/ \
-H "Authorization: Bearer TU_ACCESS_TOKEN"
Endpoint de análisis de incidentes
Copiar código
Bash
curl -X POST http://127.0.0.1:8000/api/incident/analyze/ \
-H "Content-Type: application/json" \
-H "Authorization: Bearer TU_ACCESS_TOKEN" \
-d '{
  "date": "2026-01-01 15:00:00",
  "anonymous": true,
  "channel": "web",
  "reporter": {
    "relationship_to_company": "employee",
    "country": "México"
  },
  "people": {
    "offender": {
      "name": "Carlos López",
      "position": "Gerente",
      "department": "Compras"
    }
  },
  "incident": {
    "type": "fraud",
    "description": "Mi jefe aprobó contratos a un proveedor familiar.",
    "approximate_date": "2025-12",
    "is_ongoing": true
  },
  "location": {
    "city": "Ciudad de México",
    "work_related": true
  },
  "evidence": {
    "has_evidence": true,
    "description": "Correos y contratos"
  }
}'
Ejemplo de respuesta
Copiar código
Json
{
  "date": "2026-01-01 15:00:00",
  "anonymous": true,
  "channel": "web",
  "reporter": {
    "relationship_to_company": "employee",
    "country": "México"
  },
  "people": {
    "offender": {
      "name": "Carlos López",
      "position": "Gerente",
      "department": "Compras"
    }
  },
  "incident": {
    "type": "fraud",
    "description": "Mi jefe aprobó contratos a un proveedor familiar.",
    "approximate_date": "2025-12",
    "is_ongoing": true
  },
  "location": {
    "city": "Ciudad de México",
    "work_related": true
  },
  "evidence": {
    "has_evidence": true,
    "description": "Correos y contratos"
  },
  "analysis_date": "2026-01-09 02:27:11",
  "ai_engine": "EthicsAI v1.0 (simulated)",
  "risk_level": "ALTO",
  "summary": "Posible conflicto de interés y fraude corporativo.",
  "recommendation": "Escalar al comité de ética, preservar evidencia y activar protocolo interno de investigación.",
  "confidence_score": 0.87
}
![Pantalla de login](docs/captura1.png)
![Respuesta del endpoint](docs/captura2.png)
Autor
Alexander Gutierrez
Proyecto realizado para pruebas técnicas de entrevistas y demostración de conocimientos en Django, REST API y JWT Authentication.
Licencia
MIT License

