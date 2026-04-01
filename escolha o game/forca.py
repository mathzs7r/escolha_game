import random

def jogar(): 
    while True:
        print("Escolha o tema")
        print(" 1-Animais")
        print(" 2-Carros")
        print(" 3-Escola")
        print(" 4-Jogos")
        print(" 5-Não Quero ser Mogado")
    
        
        try:
            opcao = int(input("Digite a opção (1 a 5): "))
            
            if opcao == 1: arquivo_nome = "animais.txt"
            elif opcao == 2: arquivo_nome = "carros.txt"
            elif opcao == 3: arquivo_nome = "escola.txt"
            elif opcao == 4: arquivo_nome = "jogo.txt"
            elif opcao == 5: return
            else: raise ValueError
            
            with open(arquivo_nome, "r", encoding="utf-8") as arquivo:
                palavras = [linha.strip().upper() for linha in arquivo]
            break 
        except:
            print("Opção inválida ou arquivo não encontrado!")

    palavra = random.choice(palavras)
    letras_acertadas = ["_" for letra in palavra]

    acertou = False
    enforcou = False
    erros = 0
    limite_erros = 6

    while not acertou and not enforcou:
        print("\n" + " ".join(letras_acertadas))
        print(f"Erros: {erros} de {limite_erros}")
        
        chute = input("Digite uma letra: ").strip().upper()

        if chute in palavra:
            indice = 0
            for letra in palavra:
                if chute == letra:
                    letras_acertadas[indice] = letra
                indice += 1
        else:
            erros += 1
            print(f"Errou! Sobram {limite_erros - erros} tentativas.")

        enforcou = erros == limite_erros
        acertou = "_" not in letras_acertadas

    if acertou:
        print("\n" + " ".join(letras_acertadas))
        print("Você é o Mogador??? Brabo!")
    else:
        print(f"\n1000- de Aura... A palavra era: {palavra}")

if __name__ == "__main__":
    jogar()
