
import os
import time


def quebrar_texto():
    os.system('cls' if os.name == 'nt' else 'clear')


def _animar_texto(mensagem):
    for letra in mensagem:
        print(letra, end="", flush=True)
        time.sleep(0.05)


def texto(mensagem):
    if isinstance(mensagem, (list, tuple)):
        mensagem = "".join(mensagem)

    _animar_texto(mensagem)


def pergunta(mensagem):
    _animar_texto(mensagem)
    return input()
