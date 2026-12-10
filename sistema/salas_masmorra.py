import random
import time
from sistema.texto_animado import texto, pergunta, quebrar_texto
from sistema.gerenciar_dados import carregar_json

elementos = ["Fogo", "Água", "Terra", "Ar", "Gelo", "Trevas", "Raio", "Veneno", "Luz", "Natureza"]
tamanho_recompensa = ["Pequeno", "Médio", "Grande"]
inimigo = [False, True]
recompensa = [False, True]
sala = ["paredes comuns", "escadarias longas para baixo", "escadarias longas para cima", "espinhos pontudos"]
quantidade = None

class Salas:
    def __init__(self, estrutura, elemento, inimigo, recompensa):
        self.estrutura = estrutura
        self.elemento = elemento
        self.inimigo = inimigo
        self.recompensa = recompensa

    def gerar_sala():
        return Salas(random.choice(sala), random.choice(elementos), random.choice(inimigo), random.choice(recompensa))
    
    def narrar(sala_nova):
        quebrar_texto()
        texto(f"\nVocê entrou em uma sala com {sala_nova.estrutura}.\n")
        time.sleep(1)

        if sala_nova.elemento == "Fogo":
            texto("A sala está cheia de chamas ardentes. \n")
            time.sleep(1)

        elif sala_nova.elemento == "Água":
            texto("A sala está cheia de água.\n")
            time.sleep(1)

        elif sala_nova.elemento == "Terra":
            texto("A sala está cheia de terra e pedras.\n")
            time.sleep(1)

        elif sala_nova.elemento == "Ar":
            texto("A sala está cheia de ventos fortes.\n")
            time.sleep(1)

        elif sala_nova.elemento == "Gelo":
            texto("A sala está preenchida por um frio congelante.\n")
            time.sleep(1)

        elif sala_nova.elemento == "Trevas":
            texto("A sala está envolta em trevas.\n")
            time.sleep(1)

        elif sala_nova.elemento == "Raio":
            texto("A sala está cheia de eletricidade.\n")
            time.sleep(1)

        elif sala_nova.elemento == "Veneno":
            texto("A sala está cheia de gases venenosos.\n")
            time.sleep(1)

        elif sala_nova.elemento == "Luz":
            texto("luzes intensas invadem a sala.\n")
            time.sleep(1)

        elif sala_nova.elemento == "Natureza":
            texto("A sala está cheia de plantas e flores.\n")
            time.sleep(1) 

        if sala_nova.inimigo:
            texto("Um inimigo aparece!\n")
            time.sleep(1)

        else:
            texto("Não há inimigos nesta sala.\n")
            time.sleep(1)

        if sala_nova.recompensa:
            texto("há recompensas nesta sala.\n")
            time.sleep(1)

        else:
            texto("Não há recompensas nesta sala.\n")
            time.sleep(1)
