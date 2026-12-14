# Bitácora de Uso de Inteligencia Artificial (Hito 4 - Fudo REST)

* **Asistente utilizado:** Google Gemini
* **Modalidad de uso:** Apoyo guiado para arquitectura desacoplada en Django REST Framework, configuración de seguridad JWT/CORS y validación de contrato JSON.

---

## Prompt 1: Configuración de CORS, SimpleJWT y Archivos Multimedia
* **Rol:** Actúa como un ingeniero Back-End especializado en Django REST Framework y seguridad de APIs.
* **Tarea:** Guíame paso a paso para configurar `settings.py` y `urls.py` habilitando CORS para el cliente Vite (`http://localhost:5173`), autenticación mediante tokens JWT (`SimpleJWT`) y servicio de archivos multimedia (`/media/`).
* **Contexto:** Estoy construyendo una API RESTful en Django para conectar con un Front-End en React/Vite intocable que corre en el puerto 5173. Necesito que las peticiones públicas (`GET`) funcionen sin bloqueo CORS y que las mutaciones (`POST`, `PATCH`, `DELETE`) exijan cabecera `Authorization: Bearer <token>`.
* **Formato:** Entrega los bloques exactos de configuración para `INSTALLED_APPS`, `MIDDLEWARE`, `REST_FRAMEWORK`, `CORS_ALLOWED_ORIGINS` y las rutas `/api/token/` y `/api/token/refresh/`.

---

## Prompt 2: Serializadores con Validaciones de Negocio y Endpoints REST
* **Rol:** Eres un desarrollador senior en Python y Django REST Framework.
* **Tarea:** Implementa los serializadores (`ModelSerializer`) y vistas (`APIView` y `ModelViewSet`) para los modelos `InfoRestaurante`, `CategoriaMenu` y `Plato`.
* **Contexto:** El Front-End espera un único objeto JSON en `/api/restaurante/` y listas en `/api/categorias/` y `/api/platos/`. Además, `PlatoSerializer` debe exponer `categoria_nombre` como solo lectura, validar que el precio sea mayor a 0 y bloquear códigos terminados en `-TST`.
* **Formato:** Proporciona el código completo y limpio de `serializers.py`, `views.py` y `urls.py` usando permisos `IsAuthenticatedOrReadOnly` para proteger la gestión de platos.