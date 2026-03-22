def mostrar_menu():
    print("\n===== SISTEMA MUSICAS FAVORITAS =====")
    print("1 - Ver artistas")
    print("2 - Ver músicas de um artista")
    print("3 - Adicionar música")
    print("4 - Adicionar novo artista")
    print("5 - Remover música")
    print("6 - Sair")


musicos_favoritos = {
    "Axl Rose": ["November Rain", "Patience", "Paradise City"],
    "Iron Maiden": ["Wasting Love", "Dance of Death", "The Trooper"]
}


while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("\nArtistas disponíveis:")
        for artista in musicos_favoritos.keys():
            print(f"- {artista}")

    elif opcao == "2":
        artista = input("Digite o nome do artista: ")
        if artista in musicos_favoritos:
            print(f"\nMúsicas de {artista}:")
            for musica in musicos_favoritos[artista]:
                print(f"- {musica}")
        else:
            print("Artista não encontrado.")

    elif opcao == "3":
        artista = input("Digite o artista: ")
        if artista in musicos_favoritos:
            musica = input("Digite o nome da música: ")
            musicos_favoritos[artista].append(musica)
            print("Música adicionada!")
        else:
            print("Artista não encontrado.")

    elif opcao == "4":
        artista = input("Digite o nome do novo artista: ")
        if artista not in musicos_favoritos:
            musicos_favoritos[artista] = []
            print("Artista adicionado!")
        else:
            print("Artista já existe.")

    elif opcao == "5":
        artista = input("Digite o artista: ")
        if artista in musicos_favoritos:
            musica = input("Digite a música para remover: ")
            if musica in musicos_favoritos[artista]:
                musicos_favoritos[artista].remove(musica)
                print("Música removida!")
            else:
                print("Música não encontrada.")
        else:
            print("Artista não encontrado.")

    elif opcao == "6":
        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida.")

        