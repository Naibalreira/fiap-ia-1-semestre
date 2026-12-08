

def criar_tabuleiro():
    matriz_tabuleiro = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]
    return matriz_tabuleiro
 
def exibir_tabuleiro(tabuleiro):
    print("\n     1   2   3")
    for l, linha in enumerate(tabuleiro):
        print(f" {l + 1} | " + " | ".join(linha) + " |")
        if l < 2:
            print("   -------------")
    print()
 
def verificar_tabuleiro(tabuleiro, jogador):
    for l in range(3):
        if all(tabuleiro[l][c] == jogador for c in range(3)):
            return True
 
    for c in range(3):
        if all(tabuleiro[c][l] == jogador for l in range(3)):
            return True
 
    if all(tabuleiro[l][l] == jogador for l in range(3)) or \
       all(tabuleiro[l][2 - l] == jogador for l in range(3)):
        return True
    return False
 
def verificar_empate(tabuleiro):
    for linha in tabuleiro:
        if " " in linha:
            return False
    return True
 
def jogada_valida(tabuleiro, linha, coluna):
    if linha not in [0, 1, 2] or coluna not in [0, 1, 2]:
        return False    
    if tabuleiro[linha][coluna] != " ":
        return False
    return True



