# Agropecuaria Tierra Fértil - Django Landing Page (Proyecto)
Proyecto mínimo de Django que contiene una landing page para *Agropecuaria Tierra Fértil*.
Incluye:
- Página principal con hero, propuesta de valor, productos, sobre nosotros, testimonios y formulario de contacto.
- Modelo `Contact` para almacenar leads.
- CSS base con paleta de colores y tipografías sugeridas (Google Fonts link en template).
- Archivo requirements.txt

## Estructura
- tierrafertil_site/ (django project)
- landing/ (app con vistas, modelos, templates, static)
- db.sqlite3 (se crea tras migraciones)
- requirements.txt

## Instalación rápida (local)
1. Crear un entorno virtual e instalar dependencias:
```bash
python -m venv venv
source venv/bin/activate   # o venv\Scripts\activate en Windows
pip install -r requirements.txt
```
2. Migraciones y crear superusuario:
```bash
python manage.py migrate
python manage.py createsuperuser
```
3. Ejecutar servidor:
```bash
python manage.py runserver
```
4. Abrir http://127.0.0.1:8000/

## Notas
- Las fuentes de Google están referenciadas en templates; necesitarás conexión a Internet para cargarlas en producción/local.
- SMTP / envío de correos no está configurado; los leads se guardan en la base de datos. Puedes configurar `EMAIL_BACKEND` en `settings.py`.
- Ajusta `ALLOWED_HOSTS` en `settings.py` para despliegue.


---
## Revisión del 'profesor' — correcciones aplicadas
He revisado el código como profesor de programación y aplicado las siguientes correcciones y mejoras:
1. **settings.py**
   - Uso de `os.environ.get('DJANGO_SECRET_KEY', ...)` para facilitar la configuración segura del `SECRET_KEY` en producción.
   - `ALLOWED_HOSTS` configurado para entorno local: `['127.0.0.1','localhost']`. Ajustar en despliegue.
   - `TIME_ZONE` corregido a `Europe/Paris` (requerimiento del proyecto).
2. **URLs del proyecto**
   - Eliminado un `RedirectView` conflictivo en `tierrafertil_site/urls.py` que podía producir un bucle de redirección al usar dos rutas raíz idénticas. Ahora las URLs registran correctamente la app `landing` y el admin.
3. **Notas y recomendaciones adicionales**
   - Cambiar `SECRET_KEY` por una variable de entorno en producción y no dejar la clave por defecto.
   - Configurar `EMAIL_BACKEND` y variables SMTP para envío de correos reales (actualmente los leads se guardan en DB).
   - Ejecutar pruebas básicas y revisar `DEBUG=False` y `ALLOWED_HOSTS` antes de desplegar en producción.
   - Considerar `collectstatic` y configuración de almacenamiento para archivos estáticos en el servidor de producción.
---

