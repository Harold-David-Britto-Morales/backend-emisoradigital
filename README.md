# Emisora Digital - Backend API

Backend de la plataforma web para la **emisora comunitaria del CDV (Centro de Desarrollo Vecinal)**.

Este sistema permite gestionar la información pública de la emisora y servir los datos necesarios para el frontend de la plataforma web.

---

## Tecnologías utilizadas

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- JWT Authentication
- Uvicorn

---

## Arquitectura del sistema

El sistema se divide en dos partes principales:

Frontend (React)
↓
Backend API (FastAPI)
↓
Base de datos (PostgreSQL)

La transmisión de audio se realiza mediante un servidor de streaming externo.

Software de transmisión → Servidor de streaming → Plataforma web

Herramientas utilizadas para transmisión:

- BUTT (Broadcast Using This Tool)
- Icecast

---

## Funcionalidades principales

El backend proporciona una API para gestionar:

- Autenticación de administradores
- Gestión de eventos comunitarios
- Gestión de noticias
- Repositorio de documentos PDF
- Programación de contenido de la emisora

---

## Estructura del proyecto

```
backend
│
├── app
│   │
│   ├── main.py
│   │   Punto de entrada de la API
│   │
│   ├── database.py
│   │   Configuración de conexión con PostgreSQL
│   │
│   ├── models
│   │   Modelos de base de datos (SQLAlchemy)
│   │
│   ├── schemas
│   │   Esquemas de validación (Pydantic)
│   │
│   ├── routes
│   │   Endpoints de la API
│   │
│   └── services
│       Lógica de negocio del sistema
│
├── .env
│   Variables de entorno
│
├── requirements.txt
│   Dependencias del proyecto
│
└── README.md
```
## Instalación del proyecto

### 1. Clonar repositorio

```bash
git clone https://github.com/Harold-David-Britto-Morales/emisoradigital-backend-