import random
import time
from sistema.texto_animado import texto, pergunta, quebrar_texto

arma = ["Espada", "Arco", "Cajado", "Adaga", "Machado"]
pocoes = ["Poção de vida", "Poção de mana", "Poção de força", "Poção de defesa"]
armaduras = ["Armadura de Couro", "Armadura de Ferro", "Armadura de Aço", "Armadura de platina"]


class Item:
    def __init__ (self, tipo_arma, tipo_armadura, tipo_pocao, dano, defesa, efeito):
        self.tipo_arma = tipo_arma
        self.tipo_armadura = tipo_armadura
        self.tipo_pocao = tipo_pocao
        self.dano = dano
        self.defesa = defesa
        self.efeito = efeito

    def __str__(self):
        if self.tipo_arma:
            return f"{self.tipo_arma} (Dano: {self.dano})"
        
        elif self.tipo_armadura:
            return f"{self.tipo_armadura} (Defesa: {self.defesa})"
        
        elif self.tipo_pocao:
            return f"{self.tipo_pocao} (Efeito: {self.efeito})"

    def gerar_arma():
        return Item(random.choice(arma), None, None, random.randint(5, 20), None, None)

    def gerar_armadura():
        return Item(None, random.choice(armaduras), None, None, random.randint(5, 20), None)

    def gerar_pocao():
        return Item(None, None, random.choice(pocoes), None, None, random.randint(5, 20))

    def narrar_item():
        item_gerado = random.choice([Item.gerar_arma(), Item.gerar_armadura(), Item.gerar_pocao()])

        quebrar_texto()
        pergunta("Pressione ENTER para coletar o item...")
        if item_gerado.tipo_arma:
            texto(f"Você encontrou uma arma: {item_gerado.tipo_arma} com {item_gerado.dano} de dano.")

        elif item_gerado.tipo_armadura:
            texto(f"Você encontrou uma armadura: {item_gerado.tipo_armadura} com {item_gerado.defesa} de defesa.")

        elif item_gerado.tipo_pocao:
            texto(f"Você encontrou uma poção: {item_gerado.tipo_pocao} com efeito de {item_gerado.efeito}.")

        time.sleep(1)
        return item_gerado

