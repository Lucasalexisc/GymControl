---
title: "guia_defensa_diapos_1-6.md"
source: "C:\Users\lucas\OneDrive\Escritorio\UADE\2026\Segundo cuatrimestre\1. Algoritmos\Segundo Parcial\GymControl\Documentacion\guia_defensa_diapos_1-6.md"
type: "Archivo (.md)"
converted_at: "2026-11-16 15:52:09"
estimated_tokens: 1243
---

# GymControl – Guía para la defensa (diapositivas 1 a 6)

## Diapositivas 1 a 6

**1 · Portada**
Es la segunda parte de GymControl. Mostramos dos cosas: los bugs que marcó el profesor en la devolución y lo que agregamos. Nombrás a los integrantes, a los docentes y el repo de GitHub.

**2 · Recorrido**
La presentación tiene tres bloques:
- **01** Los dos bugs de la devolución.
- **02** Otras correcciones a la Parte 1.
- **03** Lo nuevo: JSON, auditoría, tuplas, conjuntos, login alternativo y pruebas.

**3 · Devolución de la Parte 1**
El profesor hizo dos observaciones:
1. Al dar de baja a un socio inscripto, el cupo de su clase no se liberaba.
2. Usábamos `try/except` con un `except` genérico, que atrapa cualquier error.

Las siguientes diapositivas muestran cómo arreglamos la primera.

**4 · Bug 1, antes**
En `eliminar_afiliados()` se borraban las inscripciones del socio y después el socio. Nunca se sumaba +1 al cupo de la clase. Resultado: la clase quedaba con un lugar ocupado por alguien que ya no existe.

**5 · Bug 1, después**
- Ahora se llama primero a `liberar_cupos_de_afiliado()` y recién después se borran las inscripciones y el socio.
- **El orden importa:** si borrás las inscripciones antes, ya no sabés en qué clases estaba el socio.
- Después de la baja se guarda en el JSON (`guardar_datos()`) y se registra en `auditoria.txt`. También se le muestra al usuario cuántos cupos se liberaron.

**6 · La función nueva `liberar_cupos_de_afiliado()`**
- Recorre las inscripciones. Por cada inscripción **activa** del socio, busca la clase y le suma 1 al cupo. Devuelve cuántos cupos liberó.
- **Solo cuenta las activas** porque una inactiva ya devolvió su cupo en `baja_inscripcion()`. Si la sumara otra vez, la capacidad quedaría inflada.
- **Recibe las matrices por parámetro** para poder probarla sin tocar los datos reales. Esto conecta con las pruebas de la diapositiva 7.

---

## Resumen de las modificaciones (ayuda memoria)

### Bugs de la devolución
- **Cupo al dar de baja un socio:** ahora se libera el cupo antes de borrar sus inscripciones, y solo el de las activas. Lo cubren las pruebas 9 y 10:
  - Prueba 9: un socio sin inscripciones libera 0 cupos.
  - Prueba 10: con una inscripción activa y una inactiva, solo la activa devuelve cupo.
- **`except` genérico:** cada `try` atrapa solo los errores que pueden pasar ahí. Por ejemplo `ValueError`/`TypeError` en `es_entero`, `FileNotFoundError` y `JSONDecodeError` al cargar el JSON, `OSError` al escribir archivos, y `EOFError`/`KeyboardInterrupt` en la entrada.

### Otras correcciones a la Parte 1
- **Ordenamientos:** reemplazamos la selección, inserción y burbujeo escritos a mano por `sorted(..., key=lambda ...)`.
- **Modificación de socios y clases:** antes pedía todos los campos seguidos. Ahora hay un submenú para cambiar un atributo por vez. Se guarda una copia del socio antes de editar (`socio_anterior`), así solo se guarda y se audita si algo cambió de verdad.
- **Login:** ya no se bloquea a los 3 intentos. Se puede reintentar sin límite, cambiar de método o salir, y cada intento queda auditado.
- **Nombres en castellano:** `affiliates` pasó a `socios`, `login()` a `iniciar_sesion()`, etc.
- **Modularización:** pasamos de un único `tp.py` a `main.py` más 13 módulos en `src/`.
- **Datos:** antes vivían solo en memoria y se perdían al salir. Ahora se guardan en `datos_gimnasio.json` y `auditoria.txt`.

### Mejoras nuevas
- **Persistencia en JSON:**
  - Cada alta, baja o modificación guarda en el momento.
  - Al arrancar se cargan los datos antes del login.
  - Las listas se reemplazan en el lugar (`socios[:] = ...`), así todos los módulos ven los datos cargados.
  - Si el archivo no existe, se crea con los datos iniciales.
- **Auditoría en `.txt`:** se abre en modo agregar (`"a"`) y cada evento tiene un número correlativo (`EV-0001`) que sigue entre ejecuciones. Registra los accesos y cada alta, baja y modificación.
- **Tuplas y diccionarios:**
  - El horario de una clase es una tupla `(días, inicio, fin)`. Al ser inmutable, se cambia completo y se vuelve a validar.
  - Un diccionario normaliza los días: "miercoles" y "MIERCOLES" quedan como "Miércoles".
  - Como JSON no guarda tuplas, `reconstruir_horario()` las rearma al cargar.
- **Conjuntos:** los socios sin clases activas salen de una resta: todos los códigos menos los que tienen inscripción activa. También se usan para listar disciplinas sin repetir.
- **Login alternativo:** se puede entrar con contraseña o respondiendo una pregunta de seguridad. La respuesta se normaliza ("Azul" y "azul" valen igual).
- **Pruebas unitarias:** 12 pruebas sobre 9 funciones, todas aprobadas. Hay 4 de casos válidos, 3 de inválidos, 2 de límite y 3 de dominio (el cupo, los conjuntos y guardar/cargar el JSON). Se corren con `python test_gymcontrol.py`, sin pasar por el menú ni el login.

**Números del cierre:** 2 bugs corregidos, 6 correcciones, 6 funcionalidades nuevas y 12/12 pruebas aprobadas.
