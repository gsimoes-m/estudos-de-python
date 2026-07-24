#Criar uma função que percorra uma lista de dicionários usando um 
# loop e utilize uma outra função para mostrar cada produto um por 
# um de forma organizada.
def exibir_produto(valor):
   for chave, produto in valor.items():
       print(f"{chave.capitalize()}: {produto}")


#def listar_todos(lista_produtos):
 #   for
catalogo = [{}]
indice = 0
while True:
    opcao = input("1. Controle do Dicionário Atual | 2. Finalizar um Dicionário | 3. Sair do sistema | 4. Função de Exibição de Produtos ").strip()
    if opcao == "3":
        print("Você finalizou o sistema!")
        print(catalogo)
        break
    elif opcao == "2":
        catalogo.append({})
        indice += 1
        print(catalogo)

    elif opcao == "1":
        nova_chave = input("Digite sua nova chave de dicionário: ").strip()
        print(f"Nova chave de dicionário {nova_chave} cadastrada com sucesso!")
        valor = input(f"\nQual valor você quer agregar à {nova_chave}: ")
        print(f"\nValor {valor} adicionado à chave {nova_chave} com sucesso!")
        catalogo[indice][nova_chave] = valor
    elif opcao == "4":
        for i, dic in enumerate(catalogo):
            exibir_produto(catalogo[i])
    elif opcao.isdigit():
        print("Apenas os números 1, 2 e 3 são aceitos neste controle")


