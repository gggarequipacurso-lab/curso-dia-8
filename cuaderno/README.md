# `cuaderno/` · La clase

**Es la parte principal del día.** Aquí sigues la explicación y haces los ejercicios.

| | |
|---|---|
| **¿La necesito?** | Sí, todos |
| **¿Dónde se ejecuta?** | En VS Code, con el kernel **Curso agentes (.venv)** |
| **¿Llama al modelo?** | El agente, sí: casi toda la clase. Las herramientas, los cajones y las cuentas de coste, no |

## Archivos
| Archivo | Para qué |
|---|---|
| `codigo_sesion08.ipynb` | **Abre este.** El código de clase, los dibujos de cada grafo, qué hace cada línea y los ejercicios |
| `soluciones_sesion08.ipynb` | Los ejercicios resueltos. Míralo solo después de intentarlo |

## Pasos
1. Abre `codigo_sesion08.ipynb`.
2. Arriba a la derecha elige el kernel **Curso agentes (.venv)**.
3. Ejecuta las celdas **en orden**, de arriba abajo, con Mayús+Intro.

## Cómo hacer un ejercicio
1. Lee el enunciado y mira el **dibujo**, si lo hay.
2. Sigue el **paso a paso**: dice exactamente qué tocar.
3. Cambia solo eso. Casi siempre son los tres puntos `...`, y nunca hay que escribir más de una línea.
4. Ejecuta la celda y, después, la de **comprobación** que tiene debajo.

| Sale | Significa |
|---|---|
| `✔ … correcto` | Hecho. Pasa al siguiente |
| `✘ … todavía no. Pista: …` | Sigue la pista. Mientras no lo resuelvas, es normal verlo |
| Un error largo en rojo | Suele ser que quedan los `...` sin cambiar. Lee la última línea |

¿Se te resiste uno? Pasa al siguiente: solo dependen de las celdas de clase.

## Si algo falla
| Síntoma | Arreglo |
|---|---|
| `NameError: name '…' is not defined` | Falta ejecutar una celda anterior. Reinicia el kernel y ejecuta desde el principio |
| `Faltan en el .env: […]` | Añade esas variables a tu `.env` y vuelve a ejecutar la celda de preparación |
| `GraphRecursionError` | El agente se ha quedado sin pasos: sube un poco `recursion_limit` o aclara la descripción de la herramienta |
| El agente no sabe de qué cliente hablas | Has cambiado el nombre del caso (`thread_id`): cada caso tiene su propia libreta |
| `Function must have a docstring` | Falta la descripción de la herramienta, entre comillas triples |
| Error 429 | La cuota es compartida: espera un minuto y repite la celda |
