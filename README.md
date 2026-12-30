# Día 8 · Agentes: memoria, bucles y control de errores

Programa **Desarrollo de Agentes de IA y Automatización Inteligente** · Caja Arequipa

Empezamos con un recordatorio: la práctica de herramientas de la sesión 7, resuelta. Después montamos un agente: un modelo que pide herramientas en bucle. Le damos dos memorias, le ponemos frenos y medimos lo que cuesta.

## ¿Qué parte uso?

| Si quieres… | Usa | ¿Hace falta? |
|---|---|---|
| **Seguir la clase y hacer los ejercicios** | [`cuaderno/`](cuaderno/) | **Sí, empieza aquí** |
| Ver los programas completos, en la terminal | [`practica/`](practica/) | No, es para ampliar |
| Los documentos de la entidad | [`datos/`](datos/) | Ya está lista: no hay que tocarla |

Cada carpeta tiene su `README.md`: para qué sirve, los pasos, qué deberías ver y qué hacer si falla.

## Las palabras de hoy

| En clase decimos | Nombre técnico | Qué es |
|---|---|---|
| El agente | Agente | Un modelo, unas herramientas y un bucle con un máximo de vueltas |
| La libreta | Memoria corta (`checkpointer`) | Lo hablado en un caso. Cada caso tiene la suya |
| El cajón | Memoria larga (`store`) | Lo que se guarda de una persona, para todos los casos |
| Los frenos | `recursion_limit`, `timeout`… | Lo que impide que el agente gaste o espere sin fin |
| La traza | `messages` | Todo lo que ha pasado, mensaje a mensaje |

```text
                                       no
 Pregunta ──► modelo ──► ◇ ¿pide una ─────► Respuesta
                ▲        │ herramienta?
                │        │ sí
      resultado │        ▼
                └────── tools
                    (tu programa)
```

## Qué hay en este repositorio

| Archivo | Qué es |
|---|---|
| `cuaderno/codigo_sesion08.ipynb` | El código de las diapositivas, listo para ejecutar, y los laboratorios con celdas para resolverlos |
| `cuaderno/soluciones_sesion08.ipynb` | El mismo cuaderno con los ejercicios resueltos. Míralo después de intentarlo |
| `practica/herramientas.py` | Para ampliar: tres herramientas con errores que ayudan, sin modelo. Funciona sin `.env` |
| `practica/bucle_a_mano.py` | Para ampliar: un agente escrito a mano, vuelta a vuelta |
| `practica/agente_memoria.py` | Para ampliar: las dos memorias del agente |
| `practica/agente_frenos.py` | Para ampliar: máximo de pasos, tiempo de espera y coste |
| `practica/finanzas.py` | El módulo de la sesión 1 |
| `datos/corpus/` | Los documentos de la entidad |
| `.env.example` | Las variables que necesita tu `.env`, sin valores |
| `requirements_ejemplo.txt` | Todas las librerías usadas hasta hoy, con versiones fijadas |

> Este repositorio es de consulta. Tu trabajo lo haces en **tu propia carpeta**, la que creaste el día 1.

## Antes de empezar (Windows)

**1 · Descarga el material.** En esta página: **Code > Download ZIP**. Descomprímelo dentro de `C:\cursos\curso-agentes`.

**2 · Activa tu entorno**
```
cd C:\cursos\curso-agentes
code .
.venv\Scripts\Activate.ps1
```

**3 · Revisa tu `.env`.** Es el de la sesión 4. Compáralo con `.env.example` por si falta alguna variable. La primera celda del cuaderno debe decir `Entorno listo`.

### Errores típicos
| Síntoma | Arreglo |
|---|---|
| `GraphRecursionError` | El agente se ha quedado sin pasos: sube un poco `recursion_limit` o aclara la descripción de la herramienta |
| El agente no sabe de qué cliente hablas | Has cambiado el nombre del caso (`thread_id`): cada caso tiene su libreta |
| `Function must have a docstring` | Falta la descripción de la herramienta, entre comillas triples |
| Error 429 | La cuota es compartida: espera un minuto y repite la celda |
| `ModuleNotFoundError` de una librería | Kernel equivocado (*Select Kernel* > **Curso agentes (.venv)**) o instalada sin el `.venv` activado |
| VS Code pide instalar `ipykernel` en «Python 3.1x» (*Running cells with … requires the ipykernel package*) | No instales nada: está usando otro Python. Pulsa el nombre del kernel (arriba a la derecha) > *Select Another Kernel* > *Jupyter Kernel* > **Curso agentes (.venv)** (o *Python Environments* > `.venv`) |

## Laboratorio 1 (25 min): agente de consultas de cliente con memoria
**Objetivo:** Comprobar las dos memorias: la libreta de cada caso y el cajón de cada persona

Se hace en el cuaderno, con ejercicios cortos que van de menos a más. Cada uno tiene su comprobación: dice ✔ o te da una pista.

1. **Ejecuta y mira:** El agente recuerda de quién hablamos (4 min)
2. **Cambia un valor:** Pregunta por otro cliente (3 min)
3. **Cambia un valor:** Una libreta usada y una vacía (3 min)
4. **Completa los huecos:** Sigue en el mismo caso (4 min)
5. **Completa los huecos:** Guarda algo en un cajón (4 min)
6. **Escríbelo tú:** Lee el cajón desde otro caso (6 min)
7. **Reto opcional:** Que lo guarde el agente (5 min)

**Entrega:** Tu cuaderno con los ejercicios 2 a 6 marcados con ✔ y commit local.

## Laboratorio 2 (20 min): robustecer el agente y medir su coste
**Objetivo:** Un agente que se detiene a tiempo, falla con un mensaje útil y tiene un coste conocido

Se hace en el cuaderno, con ejercicios cortos que van de menos a más. Cada uno tiene su comprobación: dice ✔ o te da una pista.

1. **Ejecuta y mira:** Tu agente con tres herramientas (3 min)
2. **Ejecuta y mira:** Cuánto cuesta una pregunta (3 min)
3. **Cambia un valor:** Dale pasos suficientes (3 min)
4. **Completa los huecos:** ¿Cabe en el presupuesto? (4 min)
5. **Escríbelo tú:** Un error que ayuda (6 min)
6. **Reto opcional:** ¿Qué pregunta es más cara? (6 min)

**Entrega:** Tu cuaderno con los ejercicios 3 a 5 en ✔, el coste de una consulta apuntado y commit local.

## Para ampliar: los programas completos
No hacen falta para seguir la sesión: son versiones más largas, para quien quiera ver cómo queda todo junto.
Con el `.venv` activado, desde la carpeta de este repositorio:
```
cd practica
python herramientas.py
python bucle_a_mano.py
python agente_memoria.py
python agente_frenos.py
```

Todos los datos del curso son sintéticos.
