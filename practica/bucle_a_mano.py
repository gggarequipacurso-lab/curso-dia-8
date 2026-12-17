"""Sesión 8 · Un agente escrito a mano: un modelo, herramientas y un bucle.

                             no
  Pregunta ► modelo ► ◇ ──────► Respuesta
               ▲      │ ¿pide una herramienta? sí
               └─── tu programa la ejecuta

Llama al modelo: necesita el .env de la sesión 4.
Ejecutar con:  python bucle_a_mano.py
"""
import os

from dotenv import find_dotenv, load_dotenv
from langchain.chat_models import init_chat_model

from herramientas import SISTEMA, herramientas

load_dotenv(find_dotenv(usecwd=True), override=True)
llm = init_chat_model(os.environ["LLM_MODEL"])
llm_h = llm.bind_tools(herramientas)      # el modelo ya conoce las fichas

# Para encontrar una herramienta por su nombre
por_nombre = {}
for h in herramientas:
    por_nombre[h.name] = h


def agente(pregunta, maximo=5):
    """Da vueltas hasta que el modelo contesta, o hasta el máximo."""
    msgs = [("system", SISTEMA), ("user", pregunta)]
    for vuelta in range(1, maximo + 1):
        ai = llm_h.invoke(msgs)                 # el modelo piensa
        msgs.append(ai)
        if len(ai.tool_calls) == 0:             # no pide nada: ha terminado
            print("  vueltas:", vuelta)
            return ai.content
        for pedido in ai.tool_calls:            # tu programa hace
            print("  pide:", pedido["name"], pedido["args"])
            msgs.append(por_nombre[pedido["name"]].invoke(pedido))
    return "No lo he resuelto. Te paso con un asesor."


if __name__ == "__main__":
    for pregunta in ["¿Qué productos tiene C001?",
                     "¿Qué saldo tiene AH-1001? ¿Y la cuota de S/ 8,000 a 12 meses al 28 %?"]:
        print("\nPREGUNTA:", pregunta)
        print("RESPUESTA:", agente(pregunta))
