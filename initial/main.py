from __future__ import annotations
import os
from anthropic import Anthropic

MODEL = "claude-haiku-5-5"

def requiere_api_key() -> str:
    """Lee la api desde el entorno, así no lee secretos en código"""
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("Define ANTHROPIC_API_KEY antes d ejecutar este script")
    return api_key


def main() -> None:
    client = Anthropic(api_key = requiere_api_key())
    print("Cliente inicializado correctamente")
    message = client.messages.create(
        model=MODEL,
        max_tokens=300,
        system="Dont explain me or say hi,just answer what im asking for, spanish please",
        messages=[
            {"role":"user", "content":"Dime 4 cosas que puedes hacer por aquí en terminal que no puedes hacer en chat normal"},
            {"role":"assistant", "content":"1. Ejecutar comandos en la shell y ver su salida real. 2. Leer, crear, editar y borrar archivos del sistema de ficheros. 3. Correr scripts o código y comprobar si funcionan. 4. Buscar en el proyecto (grep, find) y revisar el estado de git."}            
        ]
    )

    for block in message.content:
        if block.type=="text":
            print(block.text)

if __name__ == "__main__":
    main()
    print(__name__)
            