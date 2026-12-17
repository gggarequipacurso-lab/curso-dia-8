"""Sesión 8 · Los frenos del agente: pasos, tiempo de espera y coste.

Llama al modelo: necesita el .env de la sesión 4.
Ejecutar con:  python agente_frenos.py
"""
import os

from dotenv import find_dotenv, load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.callbacks import get_usage_metadata_callback
from langgraph.errors import GraphRecursionError

from herramientas import SISTEMA, herramientas

load_dotenv(find_dotenv(usecwd=True), override=True)

# Cuánto esperar cada respuesta y cuántas veces insistir si falla la conexión
llm = init_chat_model(os.environ["LLM_MODEL"], timeout=60, max_retries=3)
agente = create_agent(model=llm, tools=herramientas, system_prompt=SISTEMA)

# USD por millón de tokens. Son de ejemplo: pon los de tu modelo en el .env
PRECIO_ENTRADA = float(os.getenv("PRECIO_INPUT_MTOK", "0.25"))
PRECIO_SALIDA = float(os.getenv("PRECIO_OUTPUT_MTOK", "2.00"))
PRESUPUESTO = 0.02                                   # lo máximo por consulta


def atender(pregunta, pasos=12):
    """Contesta, o deriva a un asesor si se queda sin pasos."""
    try:
        r = agente.invoke({"messages": [("user", pregunta)]}, {"recursion_limit": pasos})
        return r["messages"][-1].content
    except GraphRecursionError:
        return "No lo he resuelto. Te paso con un asesor."


def coste(contador):
    """Tokens entre un millón, por su precio."""
    total = 0
    for uso in contador.usage_metadata.values():
        total += uso["input_tokens"] / 1_000_000 * PRECIO_ENTRADA
        total += uso["output_tokens"] / 1_000_000 * PRECIO_SALIDA
    return total


if __name__ == "__main__":
    print("Con 2 pasos: ", atender("¿Qué productos tiene C001?", pasos=2))
    print("Con 12 pasos:", atender("¿Qué productos tiene C001?"))

    print("\nCuánto cuesta cada pregunta")
    for pregunta in ["¿Qué productos tiene C002?",
                     "¿Qué saldo tiene la cuenta AH-9999?",
                     "¿Productos de C001, y cuota de S/ 8,000 a 12 meses al 28 %?"]:
        with get_usage_metadata_callback() as contador:
            atender(pregunta)
        usd = coste(contador)
        cabe = "cabe" if usd <= PRESUPUESTO else "NO cabe"
        print(f"  {usd:.6f} USD ({cabe} en el presupuesto)  {pregunta}")
