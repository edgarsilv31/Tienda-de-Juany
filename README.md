# Tienda de Doña Juany

Sistema de ventas para una tienda de barrio ubicada en Reynosa, Tamaulipas.
Proyecto final de la materia Fundamentos de Bases de Datos.

## Qué hace el programa

- Registra empleados de la tienda (Doña Juany, Maria, Roberto, Monica y Alberto)
- Administra el inventario de productos (botanas, dulces y refrescos)
- Registra ventas: descuenta stock y guarda cada venta en la base de datos
- Genera un reporte de ventas del día (monitoreo del negocio)

## Base de datos

El programa usa SQLite, una base de datos local que vive en el archivo
`tienda.db` dentro de esta misma carpeta. No requiere ningún servidor ni
instalación adicional: Python la maneja solo con su librería `sqlite3`.

Cada venta queda registrada permanentemente en `ventas`, y el historial de
versiones de este repositorio funciona como monitoreo en la nube:
cada actualización del programa o de la base de datos queda versionada en GitHub.

## Cómo ejecutarlo

1. Tener Python 3 instalado (no se necesitan librerías extras)
2. Abrir la terminal en esta carpeta y ejecutar: `python tienda_dona_juany.py`
3. Al ejecutarse por primera vez, el programa crea `tienda.db` automáticamente
   con el inventario inicial cargado.

## Monitoreo de la base de datos

La base de datos `tienda.db` se puede abrir con DB Browser for SQLite
para ver las tablas `productos` y `ventas` y cómo cambian tras cada venta.

## Autores

- [Tu nombre] — alumno de Fundamentos de Bases de Datos
