# Catálogo Master Motosport · Master Scooter Care (Flash 2027)

Catálogo web bilingüe (español / inglés) de combos de mantenimiento para scooters y motos de baja cilindrada de Master Motosport, Miami. Estilo visual «Miami Night Ride».

## Qué hay en este repositorio

| Ruta | Para qué sirve |
|---|---|
| `index.html` | Versión definitiva (la que abre el QR). |
| `img/`, `logo.jpg`, `cursor-moto.png` | Imágenes de la versión definitiva. El logo es el original y no se modifica. |
| `prueba/` | Versión de prueba para revisar cambios antes de publicarlos. Muestra un aviso amarillo. |
| `scripts/crear_definitiva.py` | Copia `prueba/` a la raíz como versión definitiva. |

## De dónde salen los datos

El catálogo lee en vivo la hoja de Google Sheets «Panel Catálogo Master Scooter Care»
(ID `124aZvw5MeV6hA158JGAntMXMPrjMI-D7tYn6zwRUJNY`). Los cambios en la hoja se ven en el catálogo en unos 5 minutos.
La hoja debe seguir compartida como «Cualquier persona con el enlace puede ver», o el catálogo no podrá leerla.

- Orden de los combos: columna **N**, de menor a mayor.
- Precio regular: columna **G** («PRECIO» o «Precio actual»). Precio promocional: columna **H**.
- Vacío o 0 = «Consultar precio».
- Activo SI/NO muestra u oculta cada combo o modelo.
- Botones de WhatsApp: número oficial +1 305-965-4844 (o el de la pestaña Ajustes si se llena).

## Cómo publicar un cambio de diseño

1. Edita `prueba/index.html` y revísalo en `/prueba/`.
2. Ejecuta `python3 scripts/crear_definitiva.py`.
3. Sube los cambios. GitHub Pages publica en uno o dos minutos.

Los cambios de precios, nombres o servicios no necesitan tocar el código: se hacen en la hoja.
