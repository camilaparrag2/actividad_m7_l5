## Explicación del ORM de Django

### ¿Qué hace `filter()`?

`filter()` aplica una cláusula `WHERE` a la consulta SQL que Django genera internamente. Retorna un `QuerySet` con los registros que cumplen la condición especificada. Soporta modificadores como `__gt` (mayor que), `__lt` (menor que), `__exact`, `__contains`, etc.

```python
Libro.objects.filter(autor="Gabriel García Márquez")
# → SELECT * FROM libreria_libro WHERE autor = 'Gabriel García Márquez';
```

---

### ¿Qué hace `exclude()`?

`exclude()` es el complemento lógico de `filter()`. Retorna un `QuerySet` con los registros que **no** cumplen la condición especificada. Internamente genera `WHERE NOT (condición)`.

```python
Libro.objects.exclude(paginas__lt=100)
# → SELECT * FROM libreria_libro WHERE NOT paginas < 100;
```

---

### ¿Qué hace `values()`?

`values()` transforma el `QuerySet` en una lista de diccionarios en lugar de instancias del modelo. Permite especificar qué campos incluir, reduciendo la cantidad de datos cargados desde la base de datos.

```python
Libro.objects.values('titulo')
# → [{'titulo': 'Cien años de soledad'}, {'titulo': 'El Quijote'}, ...]
```

---

### ¿Qué hace `annotate()`?

`annotate()` agrega campos calculados (agregaciones) a un `QuerySet`. Se usa junto con funciones como `Count()`, `Sum()`, `Avg()`, `Max()`, `Min()`. Cada registro del `QuerySet` resultante incluye el valor del campo anotado.

```python
Libro.objects.values('autor').annotate(cantidad=Count('id'))
# → [{'autor': 'Gabriel García Márquez', 'cantidad': 3}, ...]
# SQL: SELECT autor, COUNT(id) AS cantidad FROM libreria_libro GROUP BY autor;
```

---

### ¿Qué diferencia existe entre usar ORM y usar SQL con `raw()`?

| Característica | ORM (`filter`, `exclude`, etc.) | `raw()` |
|---|---|---|
| **Abstracción** | Alta — Django genera el SQL automáticamente | Baja — el desarrollador escribe SQL directamente |
| **Portabilidad** | Funciona con cualquier base de datos soportada | Puede requerir cambios al migrar de motor |
| **Seguridad** | Django escapa parámetros automáticamente | El desarrollador debe usar parámetros para evitar inyección SQL |
| **Resultado** | `QuerySet` de instancias del modelo (o diccionarios con `values`) | `RawQuerySet` con instancias del modelo |
| **Flexibilidad** | Limitada a lo que el ORM puede expresar | Total — cualquier SQL válido es posible |
| **Mantenimiento** | Menor — los cambios en el modelo se reflejan automáticamente | Mayor — hay que sincronizar SQL y modelo manualmente |

**En resumen:** el ORM es preferible para la mayoría de los casos por su seguridad, portabilidad y facilidad de mantenimiento. `raw()` se reserva para consultas muy complejas, reportes con agrupaciones avanzadas, o cuando se necesita aprovechar características específicas de la base de datos que el ORM no expone.
