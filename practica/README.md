# `practica/` · Los programas completos

**Lo de clase, en archivos `.py` que se ejecutan en la terminal.** Sirve para ver cómo queda todo junto.

| | |
|---|---|
| **¿La necesito?** | No para seguir la clase. Es para ampliar |
| **¿Dónde se ejecuta?** | En la terminal, con el `.venv` activado |

## Archivos, en el orden en que conviene leerlos
| Orden | Archivo | Qué hace | ¿Llama al modelo? |
|---|---|---|---|
| 1 | `herramientas.py` | Tres herramientas con errores que ayudan, probadas una a una | **No.** Funciona sin `.env` y sin internet |
| 2 | `bucle_a_mano.py` | Un agente entero escrito a mano: se ve cada vuelta | Sí |
| 3 | `agente_memoria.py` | Las dos memorias: la libreta de cada caso y el cajón de cada persona | Sí |
| 4 | `agente_frenos.py` | Máximo de pasos, tiempo de espera y coste de cada pregunta | Sí |
| — | `finanzas.py` | La función de la cuota, de la sesión 1 | No |

## Pasos
Desde la carpeta de este repositorio:
```
cd practica
python herramientas.py
python bucle_a_mano.py
python agente_memoria.py
python agente_frenos.py
```

## Qué deberías ver
| Programa | Señal de que ha ido bien |
|---|---|
| `herramientas.py` | Seis líneas; tres empiezan por ERROR, a propósito |
| `bucle_a_mano.py` | Qué pide el modelo en cada vuelta y cuántas vueltas ha dado |
| `agente_memoria.py` | En `caso-1` sabe quién es el cliente; en `caso-2` lo pregunta. El formato guardado en `caso-3` se lee en `caso-4` |
| `agente_frenos.py` | Con 2 pasos deriva a un asesor; con 12, contesta. Después, el coste de tres preguntas |

Los textos y los costes cambian en cada ejecución. Los precios son de ejemplo: pon los de tu modelo en el `.env` (`PRECIO_INPUT_MTOK` y `PRECIO_OUTPUT_MTOK`).

## Prueba a cambiar algo
| En | Cambia | Qué pasa |
|---|---|---|
| `bucle_a_mano.py` | `maximo=5` por `maximo=1` | Pide la herramienta, pero no llega a contestar |
| `agente_memoria.py` | `"caso-2"` por `"caso-1"` | Ahora sí sabe de qué cliente hablas |
| `herramientas.py` | Añade un cliente a `PRODUCTOS` | El agente ya puede contestar sobre él |

## Si algo falla
| Síntoma | Arreglo |
|---|---|
| `KeyError: 'LLM_MODEL'` | No encuentra tu `.env`, o le falta esa línea |
| `ModuleNotFoundError` | El `.venv` no está activado, o no estás dentro de `practica/` |
| Error 429 | La cuota es compartida: espera un minuto y repite |
