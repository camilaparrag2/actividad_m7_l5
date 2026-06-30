"""
Script de consultas ORM para el modelo Libro.

Demuestra el uso del ORM de Django y consultas SQL personalizadas.
Requerido por la Actividad M7_L5.
"""

import os
import sys

import django
from django.db import connection
from django.db.models import Count

# ---------------------------------------------------------------------------
# Configuración del entorno Django
# ---------------------------------------------------------------------------
# Se establece la variable de entorno con el módulo de configuración de Django.
# Se agrega el directorio raíz del proyecto al PATH para que Python pueda
# encontrar los módulos de la aplicación.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
django.setup()

# ---------------------------------------------------------------------------
# Importación del modelo
# ---------------------------------------------------------------------------
from libreria.models import Libro

# ===========================================================================
# 1. RECUPERACIÓN DE REGISTROS
# ===========================================================================

# 1.1  Todos los libros registrados
#      Libro.objects.all() retorna un QuerySet con todas las filas de la tabla.
libros_todos = Libro.objects.all()

# 1.2  Libros cuyo autor es "Gabriel García Márquez"
#      filter() aplica una cláusula WHERE en la consulta SQL generada.
libros_garcia = Libro.objects.filter(autor="Gabriel García Márquez")

# 1.3  Libros con más de 200 páginas
#      El sufijo __gt (greater than) genera la condición WHERE paginas > 200.
libros_mas_200 = Libro.objects.filter(paginas__gt=200)


# ===========================================================================
# 2. FILTROS Y EXCLUSIONES
# ===========================================================================

# 2.1  Libros disponibles
#      filter(disponible=True) equivale a WHERE disponible = TRUE.
libros_disponibles = Libro.objects.filter(disponible=True)

# 2.2  Excluir libros con menos de 100 páginas
#      exclude() es el inverso lógico de filter(): niega la condición.
#      exclude(paginas__lt=100) genera WHERE NOT paginas < 100.
libros_sin_cortos = Libro.objects.exclude(paginas__lt=100)


# ===========================================================================
# 3. CONSULTAS SQL PERSONALIZADAS
# ===========================================================================

# ------------------------------------------------------------------
# 3.1  raw()  —  SQL nativo devuelto como instancias del modelo
#      raw() ejecuta SQL crudo y mapea cada fila a una instancia de Libro.
#      A diferencia de filter(), raw() permite escribir cualquier SQL
#      válido; el desarrollador es responsable de la sintaxis y la
#      seguridad (inyección SQL).
# ------------------------------------------------------------------
libros_raw = Libro.objects.raw("SELECT * FROM libreria_libro ORDER BY titulo")

# ------------------------------------------------------------------
# 3.2  connection.cursor()  —  SQL nativo con resultado arbitrario
#      cursor.execute() ejecuta la consulta y cursor.fetchall() obtiene
#      todas las filas como tuplas. Es la capa más baja de acceso a
#      la base de datos y no mapea resultados a modelos.
# ------------------------------------------------------------------
with connection.cursor() as cursor:
    cursor.execute("""
        SELECT autor, COUNT(*) AS cantidad
        FROM libreria_libro
        GROUP BY autor
        ORDER BY cantidad DESC
    """)
    resultado_sql = cursor.fetchall()


# ===========================================================================
# 4. CAMPOS ESPECÍFICOS Y ANOTACIONES
# ===========================================================================

# ------------------------------------------------------------------
# 4.1  values()  —  solo los títulos
#      values('titulo') retorna un QuerySet de diccionarios con la
#      clave 'titulo' en lugar de instancias completas del modelo.
#      Es útil cuando solo se necesitan unos pocos campos.
# ------------------------------------------------------------------
titulos = Libro.objects.values("titulo")

# ------------------------------------------------------------------
# 4.2  annotate() + Count()  —  libros por autor
#      annotate() agrega campos calculados (agregaciones) a cada
#      grupo definido por values(). Count('id') cuenta cuántos
#      registros tiene cada autor. El resultado es un QuerySet de
#      diccionarios con 'autor' y 'cantidad'.
# ------------------------------------------------------------------
libros_por_autor = (
    Libro.objects.values("autor").annotate(cantidad=Count("id")).order_by("-cantidad")
)


# ===========================================================================
# 5. IMPRESIÓN DE RESULTADOS
# ===========================================================================

print("\n" + "=" * 60)
print("===== TODOS LOS LIBROS =====")
print("=" * 60)
for libro in libros_todos:
    estado = "Disponible" if libro.disponible else "No disponible"
    print(f"  · {libro.titulo}  |  {libro.autor}  |  {libro.paginas} págs.  [{estado}]")

print("\n" + "=" * 60)
print("===== LIBROS DE GABRIEL GARCÍA MÁRQUEZ =====")
print("=" * 60)
for libro in libros_garcia:
    print(f"  · {libro.titulo}  ({libro.paginas} págs.)")

print("\n" + "=" * 60)
print("===== LIBROS CON MÁS DE 200 PÁGINAS =====")
print("=" * 60)
for libro in libros_mas_200:
    print(f"  · {libro.titulo}  —  {libro.autor}  ({libro.paginas} págs.)")

print("\n" + "=" * 60)
print("===== LIBROS DISPONIBLES =====")
print("=" * 60)
for libro in libros_disponibles:
    print(f"  · {libro.titulo}  |  {libro.autor}")

print("\n" + "=" * 60)
print("===== LIBROS CON 100+ PÁGINAS (excluye <100) =====")
print("=" * 60)
for libro in libros_sin_cortos:
    print(f"  · {libro.titulo}  |  {libro.paginas} págs.")

print("\n" + "=" * 60)
print("===== CONSULTA raw() — ORDENADOS POR TÍTULO =====")
print("=" * 60)
for libro in libros_raw:
    print(f"  · {libro.titulo}")

print("\n" + "=" * 60)
print("===== CONSULTA SQL (cursor) — AUTORES + CANTIDAD =====")
print("=" * 60)
for autor, cantidad in resultado_sql:
    print(f"  · {autor}: {cantidad} libro(s)")

print("\n" + "=" * 60)
print("===== SOLO TÍTULOS (values) =====")
print("=" * 60)
for item in titulos:
    print(f"  · {item['titulo']}")

print("\n" + "=" * 60)
print("===== LIBROS POR AUTOR (annotate + Count) =====")
print("=" * 60)
for item in libros_por_autor:
    print(f"  · {item['autor']}: {item['cantidad']} libro(s)")

print()
