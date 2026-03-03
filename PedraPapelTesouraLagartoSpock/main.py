primeiroJogador = input("Jogador 1: Pedra, papel, tesoura, spock ou lagarto? ").lower()
segundoJogador = input("Jogador 2: Pedra, papel, tesoura, spock ou lagarto? ").lower()

match primeiroJogador, segundoJogador:
    #PEDRA
    case "pedra", "tesoura":
        print("Jogador 1 venceu")
    case "pedra", "lagarto":
        print("Jogador 1 venceu")
    #PAPEL
    case "papel", "pedra":
        print("Jogador 1 venceu")
    case "papel", "spock":
        print("Jogador 1 venceu")
    #TESOURA
    case "tesoura", "papel":
        print("Jogador 1 venceu")
    case "tesoura", "lagarto":
        print("Jogador 1 venceu")
    #SPOCK
    case "spock", "pedra":
        print("Jogador 1 venceu")
    case "spock", "tesoura":
        print("Jogador 1 venceu")
    #LAGARTO
    case "lagarto", "papel":
        print("Jogador 1 venceu")
    case "lagarto", "spock":
        print("Jogador 1 venceu")
    #EMPATE
    case primeiroJogador, segundoJogador if primeiroJogador == segundoJogador:
            print("Empate")
    #JOGADOR 2 VENCE
    case _:
        print("Jogador 2 venceu")