from board import Board

def main():
    print("=== Jogo de Xadrez (Movimentação das Peças) ===")
    board = Board()
    while True:
        board.display()
        move = input("Digite o movimento (ex: e2 e4) ou 'q' para sair: ").strip().lower()
        if move == 'q':
            print("Saindo do jogo.")
            break
        try:
            start, end = move.split()
            if board.move_piece(start, end):
                print("Movimento realizado com sucesso!")
            else:
                print("Movimento inválido.")
        except Exception as e:
            print("Entrada inválida. Use o formato 'e2 e4'.")

if __name__ == "__main__":
    main()
