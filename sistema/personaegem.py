from sistema.texto_animado import texto, pergunta, quebrar_texto
from sistema.gerenciar_dados import carregar_json

atributos_obrigatorios_classe = (
                "classe",
                "vida",
                "ataque",
                "defesa",
                "agilidade",
                "mana",
            )
classes = carregar_json("classes")
elementos = carregar_json("elementos")

if classes is None:
    raise RuntimeError("Não foi possível carregar sistema/dados/classes.json")

if elementos is None:
    raise RuntimeError("Não foi possível carregar sistema/dados/elementos.json")

lista_elementos = list(elementos.keys())

class Personagem:
    def __init__(self, nome, classe, elemento, vida, vida_max, ataque, defesa, agilidade, mana, mana_max, exp, level, min_exp, pontos, buff_forca, buff_defesa, turnos_buff_forca, turnos_buff_defesa):
        self.nome = nome
        self.classe = classe
        self.elemento = elemento

        self.vida = vida
        self.vida_max = vida_max
        self.ataque = ataque
        self.defesa = defesa
        self.agilidade = agilidade
        self.mana = mana
        self.mana_max = mana_max

        self.exp = exp
        self.level = level
        self.min_exp = min_exp
        self.pontos = pontos

        self.buff_forca = buff_forca
        self.buff_defesa = buff_defesa
        self.turnos_buff_forca = turnos_buff_forca
        self.turnos_buff_defesa = turnos_buff_defesa


    def escolher_classe():
        while True:

            texto("Escolha a classe do seu personagem")
            print("\n")
            for numero, classe in classes.items():
                texto(f"\n[{numero}] - {classe['classe']}")

            escolha_classe = pergunta("\nDigite o número da classe: ").lower().strip()
    
            if not escolha_classe.isdigit():
                texto("Escolha inválida. Por favor, digite um número.\n")
                continue

            if escolha_classe not in classes:
                texto("Escolha inválida. Por favor, escolha um número válido.\n")
                continue

            classe_escolhida = classes[escolha_classe]
            

            if any(campo not in classe_escolhida for campo in atributos_obrigatorios_classe):
                texto("Dados da classe estão incompletos no arquivo classes.json.\n")
                continue

            quebrar_texto()
            texto(f"Classe de {classe_escolhida['classe']}\n"
                  f"Vida: {classe_escolhida['vida']}\n"
                  f"Ataque: {classe_escolhida['ataque']}\n"
                  f"Defesa: {classe_escolhida['defesa']}\n"
                  f"Agilidade: {classe_escolhida['agilidade']}\n"
                  f"Mana: {classe_escolhida['mana']}\n")

            confirmar = pergunta("Você deseja escolher essa classe? (s/n): ").lower().strip()
            if confirmar == "s":
                return classe_escolhida
            
            elif confirmar == "n":
                continue

            else:
                texto("Resposta inválida. Por favor, responda com 's' para sim ou 'n' para não.\n")
                continue

    def escolher_elemento():
        while True:
            texto("Escolha o elemento do seu personagem")
            print("\n")
            for i, elemento in enumerate(lista_elementos, start=1):
                texto(f"[{i}] {elemento}\n")

            try: 
                escolha_elemento = int(pergunta("Qual elemento você deseja escolher? (Digite o número correspondente): ").strip())

                if escolha_elemento < 1 or escolha_elemento > len(elementos):
                    texto("Escolha inválida. Por favor, escolha um número válido.\n")
                    continue
                
                elemento_escolhido = lista_elementos[escolha_elemento - 1]
 
                detalhes, vantagem, desvantagem = elementos[elemento_escolhido]["descricao"], elementos[elemento_escolhido]["fortaleza"], elementos[elemento_escolhido]["fraqueza"]
                texto(
                    f"\nElemento: {elemento_escolhido}\n"
                    f"Descrição: {detalhes}\n"
                    f"Fortalezas: {vantagem}\n"
                    f"Fraquezas: {desvantagem}\n"
                )

                confirmar = pergunta("Você deseja escolher esse elemento? (s/n): ").lower().strip()

                if confirmar == "s":
                    return elemento_escolhido
                
                elif confirmar == "n":
                    continue

                else:
                    texto("Resposta inválida. Por favor, responda com 's' para sim ou 'n' para não.\n")
                    continue

            except ValueError:
                texto("Escolha inválida. Por favor, digite um número.\n")
                continue 

    def gerar_personagem():
        while True:
            nome = pergunta("Digite o nome do seu personagem: ")

            if len(nome) < 3:
                texto("O nome deve ter pelo menos 3 caracteres. Por favor, tente novamente.\n")
                continue

            elif len(nome) > 20:
                texto("O nome deve ter no máximo 20 caracteres. Por favor, tente novamente.\n")
                continue

            if " " in nome:
                texto("O nome não pode conter espaços. Por favor, tente novamente usando _, - ou qualquer outro caractere válido.\n")
                continue

            quebrar_texto()
            break

        classe = Personagem.escolher_classe()
            
        quebrar_texto()

        elemento = Personagem.escolher_elemento()
        personagem = Personagem(
            nome,
            classe["classe"],
            elemento,
            classe["vida"],
            classe["vida"],
            classe["ataque"],
            classe["defesa"],
            classe["agilidade"],
            classe["mana"],
            classe["mana"],
            0,
            1,
            100,
            0,
            0,
            0,
            0,
            0
        )

        return personagem