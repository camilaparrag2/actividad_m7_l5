# Reflexión

## ¿Qué ventajas encuentras en usar el ORM frente a SQL tradicional?

Una de las principales ventajas del ORM es que permite trabajar con la base de datos utilizando código Python, sin necesidad de escribir consultas SQL de forma manual. Esto hace que el código sea más fácil de leer, mantener y reutilizar. Además, el ORM ayuda a reducir errores de sintaxis y facilita cambiar de motor de base de datos sin tener que modificar todas las consultas.

## ¿En qué situaciones te parece útil ejecutar SQL directamente desde Django?

Ejecutar SQL directamente resulta útil cuando se necesitan realizar consultas muy específicas o complejas que son difíciles de expresar con el ORM. También puede ser conveniente para optimizar el rendimiento en ciertos casos o para aprovechar funciones propias del motor de base de datos que el ORM no soporta de forma nativa.

## ¿Qué dificultades encontraste al trabajar con consultas más avanzadas?

La principal dificultad fue comprender cuándo utilizar cada tipo de consulta, especialmente `annotate()`, `values()` y las consultas SQL con `raw()` y `connection.cursor()`. Al principio también resultó un poco confuso entender la diferencia entre realizar una consulta con el ORM y escribir una consulta SQL directamente. Sin embargo, al practicar con ejemplos fue más fácil comprender el funcionamiento y las ventajas de cada una.

![SHELLORM](/img/m7_l5.png)