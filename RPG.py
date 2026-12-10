import time
import random

from sistema.gerenciar_dados import carregar_json 
from sistema.texto_animado import texto, pergunta, quebrar_texto 
from sistema.personaegem import Personagem
from sistema.salas_masmorra import Salas, tamanho_recompensa
from sistema.itens import Item, arma, pocoes, armaduras

try:
    import msvcrt
except ImportError:
    msvcrt = None


elementos = ["Fogo", "Água", "Terra", "Ar", "Gelo", "Luz", "Trevas", "Raio", "Natureza", "Veneno"]
monstros = ["Goblin", "Esqueleto", "Slime", "Orc", "zumbi", "dragão"]

inventario = []
equipado = []

classes = carregar_json("classes")
elementos_descricao = carregar_json("elementos")

class Monstro:
    def __init__(self, tipo, elemento, vida, ataque, defesa, agilidade, exp):
        self.tipo = tipo
        self.elemento = elemento
        self.ataque = ataque
        self.defesa = defesa
        self.vida = vida
        self.agilidade = agilidade
        self.exp = exp

    def gerar_monstro():
        return Monstro(random.choice(monstros), random.choice(elementos), random.randint(50, 150), random.randint(5, 20), random.randint(10, 30), random.randint(10, 50), random.randint(10, 50))


class Recompensas:
    def __init__(self, tamanho):
            self.tamanho = tamanho

    def narrar_recompensa(tamanho):
        tamanho_escolhido = random.choice(tamanho)
        quebrar_texto()
        pergunta("Pressione ENTER para revelar a recompensa...")
        texto(f"Você encontrou uma recompensa de tamanho {tamanho_escolhido}.\n")
        time.sleep(1)

        return tamanho_escolhido


class Magias:
    def __init__(self, nome, elemento, dano, custo_mana, descricao):
        self.nome = nome
        self.elemento = elemento
        self.dano = dano
        self.custo_mana = custo_mana
        self.descricao = descricao

    def pegar_magia(elemento):
        dados_magias = carregar_json("magias")
        if dados_magias is None:
            raise RuntimeError("Não foi possível carregar sistema/dados/magias.json")

        chave = Magias.chave_magia(elemento)
        magias_disponiveis = dados_magias[chave]
        lista_magias = []

        for magia in magias_disponiveis.values():
            lista_magias.append(Magias(magia["nome"], magia["elemento"], magia["dano"], magia["custo_mana"], magia["descricao"]))

        return lista_magias

    def chave_magia(elemento):
        chaves = {
            "Fogo": "fogo",
            "Água": "agua",
            "Terra": "terra",
            "Ar": "ar",
            "Gelo": "gelo",
            "Luz": "luz",
            "Trevas": "trevas",
            "Raio": "raio",
            "Natureza": "natureza",
            "Veneno": "veneno",
        }
        return f"magias_{chaves[elemento]}"


def obter_defesa_adicional():
    for objeto in equipado:
        if objeto.tipo_armadura:
            return objeto.defesa
    return 0


def obter_dano_arma():
    for objeto in equipado:
        if objeto.tipo_arma:
            return objeto.dano
    return 0


def aplicar_exp():
    personagem.exp += monstro.exp
    
    while personagem.exp >= personagem.min_exp:
        personagem.level += 1
        personagem.exp -= personagem.min_exp
        personagem.pontos += 5
        personagem.min_exp += 50


def aplicar_pontos(pnts):
    
    while pnts > 0:
        quebrar_texto()
        texto_menu_melhoria = [f"\nVocê possui {pnts} pontos para distribuir entre seus atributos:",
        "[1] Vida",
        "[2] Ataque",
        "[3] Defesa",
        "[4] Agilidade",
        "[5] Mana"]

        try:
            
            texto(texto_menu_melhoria)
            melhoria = int(pergunta("Qual dos atributos deseja melhorar? "))

        except ValueError:
            texto("Opção inválida. Por favor, escolha um número entre 1 e 5.")
            continue
        
        if melhoria == 1:
            quebrar_texto()
            texto("Você recebeu mais 10 de vida maxima")
            personagem.vida_max += 10
            personagem.vida += min(personagem.vida_max, personagem.vida + 10)
            pnts -= 1
            personagem.pontos = pnts

        elif melhoria == 2:
            quebrar_texto()
            texto("Você recebeu mais 5 de ataque")
            personagem.ataque += 5
            pnts -= 1 
            personagem.pontos = pnts

        elif melhoria == 3:
            quebrar_texto()
            texto("Você recebeu mais 5 de defesa")
            personagem.defesa += 5
            pnts -= 1
            personagem.pontos = pnts

        elif melhoria == 4:
            quebrar_texto()
            texto("Você recebeu mais 10 de agilidade")
            personagem.agilidade += 10
            pnts -= 1
            personagem.pontos = pnts

        elif melhoria == 5 and personagem.mana_max > 0:
            quebrar_texto()
            texto("Você recebeu mais 10 de mana maxima")
            personagem.mana_max += 10
            personagem.mana = min(personagem.mana_max, personagem.mana + 10)
            pnts -= 1
            personagem.pontos = pnts

        else:
            texto("Opção inválida. Para mana, escolha apenas personagens da classe Mago.")
            continue

        continuar = pergunta("Deseja continuar distribuindo pontos? (s/n) ").strip().lower()
        
        if continuar == "s":
            continue
        
        elif continuar == "n":
            break
        
        else:
            texto("Opção inválida. Por favor, responda com 's' ou 'n'.")
            continue

    personagem.pontos = pnts

def calcular_desvio(agilidade_personagem, agilidade_monstro, turno):
    chance_total = agilidade_personagem + agilidade_monstro
    if chance_total <= 0:
        return False

    porcentagem_esquiva_jogador = (agilidade_personagem / chance_total) * 100
    porcentagem_esquiva_monstro = (agilidade_monstro / chance_total) * 100

    if turno == "monstro":
        monstro_esquivou = random.choices(
            [True, False],
            weights=[porcentagem_esquiva_jogador, 100 - porcentagem_esquiva_jogador],
            k=1
        )[0]
        return monstro_esquivou
    
    else:
        jogador_esquivou = random.choices(
            [True, False],
            weights=[porcentagem_esquiva_monstro, 100 - porcentagem_esquiva_monstro],
            k=1
        )[0]
        return jogador_esquivou
    

def calcular_dano (dano_adicional_personagem, dano_personagem, dano_monstro, defesa_adicional, defesa_personagem, defesa_monstro, elemento_jogador, elemento_monstro, elemento_sala): 
    defesa_personagem = max(0, min(100, defesa_personagem))
    defesa_monstro = max(0, min(100, defesa_monstro))
    defesa_adicional = max(0, min(100, defesa_adicional))
    multiplicador_monstro = 1
    multiplicador_jogador = 1

    multiplicador_monstro_sala = 1
    multiplicador_jogador_sala = 1

    if elemento_jogador == elemento_monstro:
        multiplicador_monstro = 1
        multiplicador_jogador = 1

    if elemento_sala == elemento_jogador:
        multiplicador_jogador_sala = 1

    if elemento_sala == elemento_monstro:
        multiplicador_monstro_sala = 1

    if elemento_jogador != elemento_monstro:
        
        if elemento_jogador == "Fogo":
            if elemento_monstro in ["Gelo", "Luz", "Trevas"]:
                multiplicador_monstro = 0.5
                multiplicador_jogador = 1.5

            elif elemento_monstro in ["Água", "Ar", "Raio"]:
                multiplicador_monstro = 1.5
                multiplicador_jogador = 0.5

            else:
                multiplicador_monstro = 1
                multiplicador_jogador = 1

        elif elemento_jogador == "Água":
            if elemento_monstro in ["Fogo", "Terra", "Luz"]:
                multiplicador_monstro = 0.5
                multiplicador_jogador = 1.5

            elif elemento_monstro in ["Gelo", "Natureza", "Veneno"]:
                multiplicador_monstro = 1.5
                multiplicador_jogador = 0.5

            else:
                multiplicador_monstro = 1
                multiplicador_jogador = 1

        elif elemento_jogador == "Ar":
            if elemento_monstro in ["Fogo", "Luz", "Veneno"]:
                multiplicador_monstro = 0.5
                multiplicador_jogador = 1.5

            elif elemento_monstro in ["Terra", "Gelo", "Raio"]:
                multiplicador_monstro = 1.5
                multiplicador_jogador = 0.5

            else:
                multiplicador_monstro = 1
                multiplicador_jogador = 1

        elif elemento_jogador == "Terra":
            if elemento_monstro in ["Ar", "Raio", "Veneno"]:
                multiplicador_monstro = 0.5
                multiplicador_jogador = 1.5

            elif elemento_monstro in ["Água", "Trevas", "Natureza"]:
                multiplicador_monstro = 1.5
                multiplicador_jogador = 0.5

            else:
                multiplicador_monstro = 1
                multiplicador_jogador = 1

        elif elemento_jogador == "Natureza":
            if elemento_monstro in ["Água", "Terra", "Raio"]:
                multiplicador_monstro = 0.5
                multiplicador_jogador = 1.5

            elif elemento_monstro in ["Gelo", "Trevas", "Veneno"]:
                multiplicador_monstro = 1.5
                multiplicador_jogador = 0.5

            else:
                multiplicador_monstro = 1
                multiplicador_jogador = 1

        elif elemento_jogador == "Veneno":
            if elemento_monstro in ["Água", "Trevas", "Natureza"]:
                multiplicador_monstro = 0.5
                multiplicador_jogador = 1.5

            elif elemento_monstro in ["Terra", "Ar", "Luz"]:
                multiplicador_monstro = 1.5
                multiplicador_jogador = 0.5

            else:
                multiplicador_monstro = 1
                multiplicador_jogador = 1

        elif elemento_jogador == "Gelo":
            if elemento_monstro in ["Água", "Ar", "Natureza"]:
                multiplicador_monstro = 0.5
                multiplicador_jogador = 1.5

            elif elemento_monstro in ["Fogo", "Luz", "Raio"]:
                multiplicador_monstro = 1.5
                multiplicador_jogador = 0.5

            else:
                multiplicador_monstro = 1
                multiplicador_jogador = 1

        elif elemento_jogador == "Raio":
            if elemento_monstro in ["Fogo", "Ar", "Gelo"]:
                multiplicador_monstro = 0.5
                multiplicador_jogador = 1.5

            elif elemento_monstro in ["Terra", "Trevas", "Natureza"]:
                multiplicador_monstro = 1.5
                multiplicador_jogador = 0.5

            else:
                multiplicador_monstro = 1
                multiplicador_jogador = 1

        elif elemento_jogador == "Luz":
            if elemento_monstro in ["Gelo", "Trevas", "Veneno"]:
                multiplicador_monstro = 0.5
                multiplicador_jogador = 1.5

            elif elemento_monstro in ["Fogo", "Água", "Ar"]:
                multiplicador_monstro = 1.5
                multiplicador_jogador = 0.5

            else:
                multiplicador_monstro = 1
                multiplicador_jogador = 1

        elif elemento_jogador == "Trevas":
            if elemento_monstro in ["Terra", "Raio", "Natureza"]:
                multiplicador_monstro = 0.5
                multiplicador_jogador = 1.5

            elif elemento_monstro in ["Fogo", "Luz", "Veneno"]:
                multiplicador_monstro = 1.5
                multiplicador_jogador = 0.5

            else:
                multiplicador_monstro = 1
                multiplicador_jogador = 1

    if elemento_jogador != elemento_sala:
        
        if elemento_jogador == "Fogo":
            if elemento_sala in ["Gelo", "Luz", "Trevas"]:
                multiplicador_jogador_sala = 1.5

            elif elemento_sala in ["Água", "Ar", "Raio"]:
                multiplicador_jogador_sala = 0.5

            else:
                multiplicador_jogador_sala = 1

        elif elemento_jogador == "Água":
            if elemento_sala in ["Fogo", "Terra", "Luz"]:
                multiplicador_jogador_sala = 1.5

            elif elemento_sala in ["Gelo", "Natureza", "Veneno"]:
                multiplicador_jogador_sala = 0.5
                
            else:
                multiplicador_jogador_sala = 1

        elif elemento_jogador == "Ar":
            if elemento_sala in ["Fogo", "Luz", "Veneno"]:
                multiplicador_jogador_sala = 1.5

            elif elemento_sala in ["Terra", "Gelo", "Raio"]:
                multiplicador_jogador_sala = 0.5

            else:
                multiplicador_jogador_sala = 1

        elif elemento_jogador == "Terra":
            if elemento_sala in ["Ar", "Raio", "Veneno"]:
                multiplicador_jogador_sala = 1.5

            elif elemento_sala in ["Água", "Trevas", "Natureza"]:
                multiplicador_jogador_sala = 0.5

            else:
                multiplicador_jogador_sala = 1

        elif elemento_jogador == "Natureza":
            if elemento_sala in ["Água", "Terra", "Raio"]:
                multiplicador_jogador_sala = 1.5

            elif elemento_sala in ["Gelo", "Trevas", "Veneno"]:
                multiplicador_jogador_sala = 0.5

            else:
                multiplicador_jogador_sala = 1

        elif elemento_jogador == "Veneno":
            if elemento_sala in ["Água", "Trevas", "Natureza"]:
                multiplicador_jogador_sala = 1.5

            elif elemento_sala  in ["Terra", "Ar", "Luz"]:
                multiplicador_jogador_sala = 0.5

            else:
                multiplicador_jogador_sala = 1

        elif elemento_jogador == "Gelo":
            if elemento_sala in ["Água", "Ar", "Natureza"]:
                multiplicador_jogador_sala = 1.5

            elif elemento_sala  in ["Fogo", "Luz", "Raio"]:
                multiplicador_jogador_sala = 0.5

            else:
                multiplicador_jogador_sala = 1

        elif elemento_jogador == "Raio":
            if elemento_sala in ["Fogo", "Ar", "Gelo"]:
                multiplicador_jogador_sala = 1.5

            elif elemento_sala in ["Terra", "Trevas", "Natureza"]:
                multiplicador_jogador_sala = 0.5

            else:
                multiplicador_jogador_sala = 1

        elif elemento_jogador == "Luz":
            if elemento_sala in ["Gelo", "Trevas", "Veneno"]:
                multiplicador_jogador_sala = 1.5

            elif elemento_sala in ["Fogo", "Água", "Ar"]:
                multiplicador_jogador_sala = 0.5

            else:
                multiplicador_jogador_sala = 1

        elif elemento_jogador == "Trevas":
            if elemento_sala in ["Terra", "Raio", "Natureza"]:
                multiplicador_jogador_sala = 1.5

            elif elemento_sala in ["Fogo", "Luz", "Veneno"]:
                multiplicador_jogador_sala = 0.5

            else:
                multiplicador_jogador_sala = 1

    if elemento_monstro != elemento_sala:
        
        if elemento_monstro == "Fogo":
            if elemento_sala in ["Gelo", "Luz", "Trevas"]:
                multiplicador_monstro_sala = 1.5

            elif elemento_sala in ["Água", "Ar", "Raio"]:
                multiplicador_monstro_sala = 0.5

            else:
                multiplicador_monstro_sala = 1

        elif elemento_monstro == "Água":
            if elemento_sala in ["Fogo", "Terra", "Luz"]:
                multiplicador_monstro_sala = 1.5

            elif elemento_sala in ["Gelo", "Natureza", "Veneno"]:
                multiplicador_monstro_sala = 0.5

            else:
                multiplicador_monstro_sala = 1

        elif elemento_monstro == "Ar":
            if elemento_sala in ["Fogo", "Luz", "Veneno"]:
                multiplicador_monstro_sala = 1.5

            elif elemento_sala in ["Terra", "Gelo", "Raio"]:
                multiplicador_monstro_sala = 0.5

            else:
                multiplicador_monstro_sala = 1

        elif elemento_monstro == "Terra":
            if elemento_sala in ["Ar", "Raio", "Veneno"]:
                multiplicador_monstro_sala = 1.5

            elif elemento_sala in ["Água", "Trevas", "Natureza"]:
                multiplicador_monstro_sala = 0.5

            else:
                multiplicador_monstro_sala = 1

        elif elemento_monstro == "Natureza":
            if elemento_sala in ["Água", "Terra", "Raio"]:
                multiplicador_monstro_sala = 1.5

            elif elemento_sala in ["Gelo", "Trevas", "Veneno"]:
                multiplicador_monstro_sala = 0.5

            else:
                multiplicador_monstro_sala = 1

        elif elemento_monstro == "Veneno":
            if elemento_sala in ["Água", "Trevas", "Natureza"]:
                multiplicador_monstro_sala = 1.5

            elif elemento_sala  in ["Terra", "Ar", "Luz"]:
                multiplicador_monstro_sala = 0.5

            else:

                multiplicador_monstro_sala = 1

        elif elemento_monstro == "Gelo":
            if elemento_sala in ["Água", "Ar", "Natureza"]:
                multiplicador_monstro_sala = 1.5

            elif elemento_sala  in ["Fogo", "Luz", "Raio"]:
                multiplicador_monstro_sala = 0.5

            else:
                multiplicador_monstro_sala = 1

        elif elemento_monstro == "Raio":
            if elemento_sala in ["Fogo", "Ar", "Gelo"]:
                multiplicador_monstro_sala = 1.5

            elif elemento_sala in ["Terra", "Trevas", "Natureza"]:
                multiplicador_monstro_sala = 0.5

            else:
                multiplicador_monstro_sala = 1

        elif elemento_monstro == "Luz":
            if elemento_sala in ["Gelo", "Trevas", "Veneno"]:
                multiplicador_monstro_sala = 1.5

            elif elemento_sala in ["Fogo", "Água", "Ar"]:
                multiplicador_monstro_sala = 0.5

            else:
                multiplicador_monstro_sala = 1

        elif elemento_monstro == "Trevas":
            if elemento_sala in ["Terra", "Raio", "Natureza"]:
                multiplicador_monstro_sala = 1.5

            elif elemento_sala in ["Fogo", "Luz", "Veneno"]:
                multiplicador_monstro_sala = 0.5

            else:
                multiplicador_monstro_sala = 1

    dano_total_jogador = ((dano_personagem + dano_adicional_personagem) * multiplicador_jogador * multiplicador_jogador_sala)
    dano_final_jogador = int(dano_total_jogador - (dano_total_jogador * defesa_monstro / 100))

    dano_total_monstro = (dano_monstro * multiplicador_monstro * multiplicador_monstro_sala)
    defesa_total_personagem = max(0, min(100, defesa_personagem + defesa_adicional))
    dano_final_monstro = int(dano_total_monstro - (dano_total_monstro * defesa_total_personagem / 100))
    return [dano_final_jogador, dano_final_monstro]


while True:
    quebrar_texto()
    texto("Panteão Elemental | RPG\n")
    start = pergunta("Deseja iniciar jogo? (s/n)")
    start = start.lower()

    if start not in ("s", "n"):
        texto("\nOpção inválida, digite apenas 's' ou 'n'\n")
        continue
        
    if start == "n":
        texto("\nFechando jogo...")
        time.sleep(1)
        exit()

    elif start == "s":
        quebrar_texto()
        texto("Crie seu personagem\n")

        personagem = Personagem.gerar_personagem()

        quebrar_texto()
        texto_hisotria = ["Em Panteão Elemental, existem diversos elementos que definem as propriedades magicas dos seres vivos e ambientes.\n",
                            "Você é um aventureiro que vive em um pequeno vilarejo chamado Marcity.\n",
                            "Um dia, saindo para explorar, encontra uma masmorra misteriosa, nela você sente diferentes energias elementais\n \n"]
        
        texto(texto_hisotria)
        escolha_sala = pergunta("Deseja entrar na masmorra? (s/n) ")
        escolha_sala = escolha_sala.lower()
        quebrar_texto()

        while True:
            if escolha_sala == "s":
                sala_nova = Salas.gerar_sala()
                Salas.narrar(sala_nova)

            elif escolha_sala == "n":
                texto("Você decide apenas ficar na sala até morrer de causas naturais.\n")
                exit()
            
            else:
                texto("Opção invalida, digite apenas 's' ou 'n'\n")
                escolha_sala = pergunta("Deseja entrar na masmorra? (s/n) ").strip().lower()
                continue
            
            if sala_nova.inimigo:
                monstro = Monstro.gerar_monstro()
                texto(f"\n Iniciando batalha...\n")
                time.sleep(2)

                if personagem.agilidade > monstro.agilidade:
                    primeiro_turno_jogador = True
                    texto("Primerio turno é seu")

                else:
                    primeiro_turno_jogador = False
                    texto("Primerio turno é do monstro")

                while personagem.vida > 0 and monstro.vida > 0:
                    quebrar_texto()

                    if primeiro_turno_jogador == False:
                        esquiva_jogador = calcular_desvio(personagem.agilidade, monstro.agilidade, "monstro")
                        if esquiva_jogador:
                            texto(f"O {monstro.tipo} atacou, mas você esquivou do ataque! \n")
                            time.sleep(1)
                            primeiro_turno_jogador = True
                            continue

                        else:
                            defesa_adicional = obter_defesa_adicional() + personagem.buff_defesa
                            dano_calculado = calcular_dano(
                                personagem.buff_forca,
                                personagem.ataque,
                                monstro.ataque,
                                defesa_adicional,
                                personagem.defesa,
                                monstro.defesa,
                                personagem.elemento,
                                monstro.elemento,
                                sala_nova.elemento
                            )
                            personagem.vida -= dano_calculado[1]
                            texto(f"O {monstro.tipo} atacou causando {dano_calculado[1]} de dano! \n")
                            time.sleep(1)

                        primeiro_turno_jogador = True

                    else:
                        texto_menu = [f"{personagem.nome} - Vida: {personagem.vida}\n",
                                        f"{monstro.tipo} - Vida: {monstro.vida}\n\n",
                                        "Opções de combate:\n",
                                        "1 - Atacar\n ",
                                        "2 - Ver inventário\n",
                                        "3 - Status",
                                        "\n 4 - Fugir\n"]

                        try:
                            texto(texto_menu)
                            escolha_turno = int(pergunta("Escolha sua ação: "))

                            if escolha_turno == 1:
                                if personagem.classe == "Mago":
                                    ataque_mago = pergunta("\nDeseja usar magia? (s/n) ").lower()

                                    if ataque_mago == "s":
                                        texto("\nMagias disponiveis:\n")
                                        magias_disponiveis = Magias.pegar_magia(personagem.elemento)
                                        texto_magias = [
                                            f"[{i}] {magia.nome} - {magia.descricao} "
                                            f"(Dano: {magia.dano}, Mana: {magia.custo_mana})\n"
                                            for i, magia in enumerate(magias_disponiveis, start=1)
                                        ]
                                        texto(texto_magias)
                                        try:
                                            escolha_magia = int(pergunta("Escolha uma magia para usar: "))
                                        except ValueError:
                                            texto("Opção inválida.")
                                            continue

                                        if escolha_magia < 1 or escolha_magia > len(magias_disponiveis):
                                            texto("Opção inválida.")
                                            continue

                                        magia_escolhida = magias_disponiveis[escolha_magia - 1]
                                        if personagem.mana >= magia_escolhida.custo_mana:
                                            personagem.mana -= magia_escolhida.custo_mana
                                            defesa_adicional = obter_defesa_adicional()
                                            dano_calculado  = calcular_dano(personagem.buff_forca, personagem.ataque + magia_escolhida.dano, monstro.ataque, defesa_adicional, personagem.defesa + personagem.buff_defesa, monstro.defesa, personagem.elemento, monstro.elemento, sala_nova.elemento)                                    
                                            monstro.vida -= dano_calculado[0]

                                        else:
                                            texto("Mana insuficiente para usar essa magia. \n")
                                            continue
                                
                                        
                                    elif ataque_mago == "n":
                                        defesa_adicional = obter_defesa_adicional()
                                        dano_arma = obter_dano_arma()
                                        desvio_monstro = calcular_desvio(personagem.agilidade, monstro.agilidade, "jogador")

                                        if desvio_monstro:
                                            texto(f"Você atacou, mas o {monstro.tipo} esquivou do ataque! \n")
                                            time.sleep(1)
                                            primeiro_turno_jogador = False
                                            continue
                                        else:
                                            dano_calculado  = calcular_dano(personagem.buff_forca, personagem.ataque + dano_arma, monstro.ataque, defesa_adicional, personagem.defesa + personagem.buff_defesa, monstro.defesa, personagem.elemento, monstro.elemento, sala_nova.elemento)                                    
                                            monstro.vida -= dano_calculado[0]

                                    else:
                                        texto("Opção invalida, digite apenas 's' ou 'n'\n")
                                        continue
                                    
                                else:
                                    defesa_adicional = obter_defesa_adicional()
                                    dano_arma = obter_dano_arma()
                                    desvio_monstro = calcular_desvio(personagem.agilidade, monstro.agilidade, "jogador")
                                    if desvio_monstro:
                                        texto(f"Você atacou, mas o {monstro.tipo} esquivou do ataque! \n")
                                        time.sleep(1)
                                        primeiro_turno_jogador = False
                                        continue

                                    dano_calculado = calcular_dano(
                                        personagem.buff_forca,
                                        personagem.ataque + dano_arma,
                                        monstro.ataque,
                                        defesa_adicional,
                                        personagem.defesa + personagem.buff_defesa,
                                        monstro.defesa,
                                        personagem.elemento,
                                        monstro.elemento,
                                        sala_nova.elemento
                                    )
                                    monstro.vida -= dano_calculado[0]

                                texto(f"Você atacou o {monstro.tipo} causando {dano_calculado[0]} de dano! \n")
                                time.sleep(1)

                                if monstro.vida > 0:
                                    personagem.vida -= dano_calculado[1]
                                    texto(f"O {monstro.tipo} atacou causando {dano_calculado[1]} de dano! \n")
                                    time.sleep(1)

                                if personagem.turnos_buff_forca > 0:
                                    personagem.turnos_buff_forca -= 1

                                    if personagem.turnos_buff_forca == 0:
                                        personagem.buff_forca = 0
                                        quebrar_texto()
                                        texto("\nO efeito da Poção de Força acabou.\n")
                                        time.sleep(1)

                                if personagem.turnos_buff_defesa > 0:
                                    personagem.turnos_buff_defesa -= 1

                                    if personagem.turnos_buff_defesa == 0:
                                        personagem.buff_defesa = 0
                                        quebrar_texto()
                                        texto("\nO efeito da Poção de Defesa acabou.\n")
                                        time.sleep(1)

                            elif escolha_turno == 2:
                                quebrar_texto()
                                
                                inventario_listado = []
                                for i in range(len(inventario)): 
                                    item = f"{i+1} - {inventario[i]}\n"
                                    inventario_listado.append(item)
                                    time.sleep(0.25)
                                
                                texto_inventario_listado = ["\nInventario:"] + inventario_listado
                                                    

                                texto(texto_inventario_listado)

                                texto("\n")

                                equipado_listado = []
                                for i in range(len(equipado)):
                                    item = f"{i+1} - {equipado[i]}\n"
                                    equipado_listado.append(item)
                                    time.sleep(0.25)

                                texto_equipado_listado = ["Equipados: \n"] + equipado_listado

                                texto(texto_equipado_listado)

                                texto_menu_inventario = ["Menu de ações do inventario:\n",
                                "1 - Equipar item do inventario\n",
                                "2 - Remover item equipado\n",
                                "3 - Consumir item do inventario\n",
                                "4 - Apagar item\n",
                                "5 - Sair\n"]

                                try:
                                    texto(texto_menu_inventario)
                                    escolha_inventario = int(pergunta("Escolha uma das opções: "))
                                    
                                    if escolha_inventario == 1:
                                        item_equipar = int(pergunta("Escolha um dos itens do seu inventário: ")) - 1
                                        if item_equipar < 0:
                                            raise IndexError
                                        item = inventario[item_equipar]

                                        if item.tipo_arma:
                                            if any(objeto.tipo_arma for objeto in equipado):
                                                texto("Você já possui uma arma.\n")
                                            else:
                                                equipado.append(item)
                                                inventario.remove(item)
                                                texto("Você equipou o item\n")

                                        elif item.tipo_armadura:
                                            if any(objeto.tipo_armadura for objeto in equipado):
                                                texto("Você já possui uma armadura.\n")
                                            else:
                                                equipado.append(item)
                                                inventario.remove(item)
                                                texto("Você equipou o item\n")

                                        elif item.tipo_pocao:
                                            texto("Não é possível equipar poções\n")

                                    elif escolha_inventario == 2:
                                        item_remover = int(pergunta("Escolha um item equipado para remover: ")) - 1
                                        if item_remover < 0:
                                            raise IndexError
                                        item = equipado[item_remover]
                                        equipado.remove(item)
                                        inventario.append(item)
                                        texto("\nItem removido dos equipados\n")

                                    elif escolha_inventario == 3:
                                        item_consumir = int(pergunta("Escolha item para consumir: ")) - 1
                                        if item_consumir < 0:
                                            raise IndexError
                                        item = inventario[item_consumir]

                                        if not item.tipo_pocao:
                                            texto("Você só pode consumir poções.\n")
                                            continue

                                        escolha_pocao = pergunta("\nDeseja consumir essa poção? (s/n) ").strip().lower()
                                        if escolha_pocao != "s":
                                            continue

                                        if item.tipo_pocao == "Poção de vida":
                                            if personagem.vida >= personagem.vida_max:
                                                texto("Você já possui vida máxima.\n")
                                                continue
                                            personagem.vida = min(personagem.vida_max, personagem.vida + item.efeito)
                                            texto(f"Você recuperou vida. Vida atual: {personagem.vida}\n")

                                        elif item.tipo_pocao == "Poção de mana":
                                            if personagem.mana_max <= 0:
                                                texto("Esta classe não possui mana.\n")
                                                continue
                                            if personagem.mana >= personagem.mana_max:
                                                texto("Você já possui mana máxima.\n")
                                                continue
                                            personagem.mana = min(personagem.mana_max, personagem.mana + item.efeito)
                                            texto(f"Você recuperou mana. Mana atual: {personagem.mana}\n")

                                        elif item.tipo_pocao == "Poção de força":
                                            personagem.buff_forca = item.efeito
                                            personagem.turnos_buff_forca = 3
                                            texto("Você recebeu um aumento temporário de força.\n")

                                        elif item.tipo_pocao == "Poção de defesa":
                                            personagem.buff_defesa = item.efeito
                                            personagem.turnos_buff_defesa = 3
                                            texto("Você recebeu um aumento temporário de defesa.\n")

                                        inventario.remove(item)

                                    elif escolha_inventario == 4:
                                        item_apagar = int(pergunta("Escolha um item para apagar: ")) - 1
                                        if item_apagar < 0:
                                            raise IndexError
                                        confirmar_delet = pergunta("Tem certeza que deseja apagar este item? (s/n) ").strip().lower()

                                        if confirmar_delet == "s":
                                            inventario.pop(item_apagar)

                                        elif confirmar_delet != "n":
                                            texto("Opção inválida\n")

                                    elif escolha_inventario == 5:
                                        continue
                                    else:
                                        texto("Opção inválida\n")

                                except (ValueError, IndexError):
                                    texto("Opção inválida. Use apenas números e escolha um item existente.\n")

                            elif escolha_turno == 3:
                                quebrar_texto()
                                texto_status = [f"{personagem.nome}\n",
                                f"lvl: {personagem.level} | exp: {personagem.exp}/{personagem.min_exp}\n",
                                f"Classe: {personagem.classe}\n",
                                f"Vida: {personagem.vida}\n",
                                f"Mana: {personagem.mana}\n",
                                f"Ataque: {personagem.ataque}\n",
                                f"Defesa: {personagem.defesa}\n \n",

                                f"{monstro.tipo} \n",
                                f"Vida: {monstro.vida}\n",
                                f"Ataque: {monstro.ataque}\n",
                                f"Defesa: {monstro.defesa}\n"]
                                texto(texto_status)
                                pergunta("\nPressione ENTER para voltar...")

                            elif escolha_turno == 4:
                                texto("Você foge da luta e para de lutar com o monstro\n")
                                break
                            
                        except ValueError:
                            texto("opção invalida, use apenas números\n")

                    if personagem.vida <= 0:
                        quebrar_texto()
                        texto("Você morreu, fim de jogo.\n")
                        recomecar = pergunta("Deseja recomeçar o jogo? (s/n) ").lower().strip()

                        if recomecar == "s":
                            inventario.clear()
                            equipado.clear()
                            personagem = Personagem.gerar_personagem()
                            escolha_sala = "s"
                            break

                        elif recomecar == "n":
                            exit()
                            break

                        else:
                            texto("Opção inválida. O jogo será encerrado.\n")
                            exit()

                    if monstro.vida <= 0:
                        quebrar_texto()
                        texto(f"Você derrotou o {monstro.tipo} e recebeu {monstro.exp} de experiência\n")
                        aplicar_exp()
                        aplicar_pontos(personagem.pontos)

                if sala_nova.recompensa and monstro.vida <= 0:
                    texto("\nPressione ENTER para ver a recompensa...")
                    tamanho = Recompensas.narrar_recompensa(tamanho_recompensa)

                    if tamanho == "Pequeno":
                        quantidade = 1

                    elif tamanho == "Médio":
                        quantidade = 2

                    elif tamanho == "Grande":
                        quantidade = 3

                    texto("\nPressione ENTER para coletar recompensa...")

                    for i in range(quantidade):
                        item = Item.narrar_item()
                        inventario.append(item)
                else:
                    pass
                
                escolha_sala = pergunta("\nDeseja entrar na próxima sala? (s/n)").strip().lower()
                while escolha_sala not in ("s", "n"):
                    texto("Opção inválida, digite apenas 's' ou 'n'\n")
                    escolha_sala = pergunta("Deseja entrar na próxima sala? (s/n)").strip().lower()

        else:
            texto("Opção invalida, digite apenas 's' ou 'n'")