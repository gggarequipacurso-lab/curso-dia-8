"""Sesión 8 · Las herramientas del agente, con errores que ayudan. Datos inventados.

No llama a ninguna API. Ejecutar con:  python herramientas.py
"""
from langchain.tools import tool

from finanzas import calcular_cuota      # la función de la sesión 1

PRODUCTOS = {"C001": "ahorro, credito_mype", "C002": "cts"}
CUENTAS = {"AH-1001": 2450.80, "AH-1002": 180.00}


@tool
def productos_cliente(id_cliente: str) -> str:
    """Productos de un cliente. El código es como C001."""
    return PRODUCTOS.get(id_cliente, "ERROR: cliente no existe")


@tool
def saldo_cuenta(numero: str) -> str:
    """Saldo de una cuenta. El número es como AH-1001."""
    if not numero.startswith("AH-"):
        return "ERROR: formato no válido. Pide uno como AH-1001."
    if numero not in CUENTAS:
        return "ERROR: esa cuenta no existe. No inventes saldo."
    return f"Saldo: S/ {CUENTAS[numero]:,.2f}"


@tool
def cuota_credito(monto: float, tea: float, plazo: int) -> str:
    """Cuota mensual. tea: 28 % es 0.28. plazo en meses.
    Si un dato no está permitido, dilo; no lo cambies."""
    # Los límites son los de la política de créditos, sección 2
    if monto < 500 or monto > 50000:
        return "ERROR: el monto va de S/ 500 a S/ 50,000."
    if plazo < 6 or plazo > 48:
        return "ERROR: el plazo va de 6 a 48 meses."
    return f"Cuota: S/ {calcular_cuota(monto, tea, plazo):,.2f}"


herramientas = [productos_cliente, saldo_cuenta, cuota_credito]
SISTEMA = ("Eres el asistente interno de la Caja. Usa las herramientas y no inventes datos. "
           "Si falta un dato, pregúntalo.")

if __name__ == "__main__":
    print("Cliente C001:  ", productos_cliente.invoke({"id_cliente": "C001"}))
    print("Cliente C999:  ", productos_cliente.invoke({"id_cliente": "C999"}))
    print("Cuenta AH-1001:", saldo_cuenta.invoke({"numero": "AH-1001"}))
    print("Cuenta 12345:  ", saldo_cuenta.invoke({"numero": "12345"}))
    print("Cuota de 8000: ", cuota_credito.invoke({"monto": 8000, "tea": 0.28, "plazo": 12}))
    print("Cuota de 80000:", cuota_credito.invoke({"monto": 80000, "tea": 0.28, "plazo": 12}))
