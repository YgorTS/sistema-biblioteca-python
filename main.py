import json


biblioteca = []

def salvar_dados():
    with open("biblioteca.json", "w") as arquivo :
        json.dump(biblioteca, arquivo, indent=4)


def carregar_dados():
    global biblioteca
    try:
        with open ("biblioteca.json","r") as arquivo:
            biblioteca = json.load(arquivo)
    except FileNotFoundError:
        biblioteca = []

def mostrar_menu():
    print("\nSistema de Biblioteca")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Emprestar livro")
    print("4 - Devolver livro")
    print("5 - Sair")

def cadastrar_livro():
    titulo = input("Título do livro: ")
    autor = input("Nome do autor: ")

    livro = {
        "titulo": titulo,
        "autor": autor,
        "disponivel": True
    }

    biblioteca.append(livro)
    salvar_dados()
    print("Livro cadastrado com sucesso!")

def listar_livros():
    if not biblioteca:
        print("Nenhum livro cadastrado.")
        return

    print("\n===== Lista de Livros =====")

    for livro in biblioteca:
        if livro["disponivel"]:
            status = "Disponível"
        else:
            status = "Emprestado"

        print(f"Título: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Status: {status}")
        print("-" * 30)

def emprestar_livro():
    titulo = input("Escreva o nome do livro para emprestar: ")

    for livro in biblioteca:
        if livro["titulo"].lower() == titulo.lower():
            if livro["disponivel"]:
                livro["disponivel"] = False
                salvar_dados()
                print("Livro emprestado com sucesso!")
            else:
                print("Livro já está emprestado.")
            return

    print("Livro não encontrado.")

def devolver_livro():
    titulo = input("Nome do livro que deseja devolver: ")

    for livro in biblioteca:
        if livro["titulo"].lower() == titulo.lower():
            if not livro["disponivel"]:
                livro["disponivel"] = True
                salvar_dados()
                print("Livro devolvido com sucesso!")
            else:
                print("Esse livro já está disponível.")
            return

    print("Livro não encontrado.")

def main():
    carregar_dados()

    while True:
        mostrar_menu()
        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_livro()
        elif opcao == "2":
            listar_livros()
        elif opcao == "3":
            emprestar_livro()
        elif opcao == "4":
            devolver_livro()
        elif opcao == "5":
            print("Encerrando o sistema")
            break
        else:
            print("Opção inválida. Tente novamente.")

main()