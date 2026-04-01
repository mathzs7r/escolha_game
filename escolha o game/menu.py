import adivinhacao
import forca

def escolha_jogo():
    print("Escolha seu Jogo! ")

    print("1 - Adivinhação")
    print("2 - Forca")

    opcao = int(input("Digite a opção desejada: "))

    if opcao == 1:
        print("Adivinhação")
        adivinhacao.jogar()
    elif opcao == 2:
        print("Forca")
        forca.jogar()
    else:
        print("Opção inválida!")

if __name__ == "__main__":
    escolha_jogo()
