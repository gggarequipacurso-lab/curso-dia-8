# `cuaderno/` · La clase

**Es la parte principal del día.** Aquí sigues la explicación y haces los ejercicios. Al principio tienes el **recordatorio de la sesión 7**: sus ejercicios ya resueltos y explicados. Ahí no hay que completar nada, solo ejecutar y leer.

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

## ¿Esto lo hago yo?
| Si el título lleva… | ¿Lo haces? |
|---|---|
| 👀 **Demostración** o ninguna señal | **No.** Es explicación: ejecuta las celdas, porque los ejercicios las necesitan, y mira. No escribas nada |
| ✍️ **Ejercicio** con número | **Sí.** Hoy son 8: del 1 al 5 en la primera práctica y del 6 al 8 en la segunda |
| ⭐ **Opcional** A o B | Solo si has terminado los ejercicios y te sobra tiempo |

## Cómo hacer un ejercicio
1. Lee **qué tienes que hacer**, en el recuadro.
2. En la celda, busca la marca `▼`: la línea que hay que tocar es **la de justo debajo**. Nunca es más de una.
3. Sigue los **pasos** y ejecuta la celda.
4. Ejecuta la celda de **comprobación** que tiene debajo y compara con «Lo tienes bien si sale».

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
