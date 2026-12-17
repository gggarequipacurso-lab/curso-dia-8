"""Sesión 8 · Las dos memorias: una libreta por caso y un cajón por persona.

Llama al modelo: necesita el .env de la sesión 4.
Ejecutar con:  python agente_memoria.py
"""
import os

from dotenv import find_dotenv, load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.config import get_store
from langgraph.store.memory import InMemoryStore

from herramientas import SISTEMA, herramientas

load_dotenv(find_dotenv(usecwd=True), override=True)
llm = init_chat_model(os.environ["LLM_MODEL"])


# ------------------------------------------------ 1. Dos herramientas para el cajón
@tool
def guardar_formato(usuario: str, formato: str) -> str:
    """Guarda cómo quiere las respuestas un usuario."""
    get_store().put(("prefs", usuario), "formato", {"valor": formato})
    return "Guardado"


@tool
def leer_formato(usuario: str) -> str:
    """Dice cómo quiere las respuestas un usuario."""
    nota = get_store().get(("prefs", usuario), "formato")
    if nota is None:                       # el cajón está vacío
        return "Sin preferencia guardada"
    return nota.value["valor"]


# ------------------------------------------------ 2. Un agente con las dos memorias
agente = create_agent(model=llm, system_prompt=SISTEMA,
                      tools=herramientas + [guardar_formato, leer_formato],
                      checkpointer=InMemorySaver(),   # corta: la libreta de cada caso
                      store=InMemoryStore())          # larga: los cajones


def preguntar(texto, caso):
    cfg = {"configurable": {"thread_id": caso}, "recursion_limit": 12}
    r = agente.invoke({"messages": [("user", texto)]}, cfg)
    print(f"\n[{caso}] {texto}")
    print("   ->", r["messages"][-1].content)


if __name__ == "__main__":
    print("MEMORIA CORTA: una libreta por caso")
    preguntar("Atiendo al cliente C001", "caso-1")
    preguntar("¿Qué productos tiene?", "caso-1")      # lo sabe: está en la libreta
    preguntar("¿Qué productos tiene?", "caso-2")      # no lo sabe: otra libreta

    print("\nMEMORIA LARGA: un cajón por persona")
    preguntar("Soy asesor-17. Guarda que quiero el formato: tres viñetas", "caso-3")
    preguntar("Soy asesor-17. ¿Qué formato tengo guardado?", "caso-4")   # otro caso, mismo cajón
