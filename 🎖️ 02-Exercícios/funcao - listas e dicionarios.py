#Criar uma função que percorra uma lista de dicionários usando um 
# loop e utilize uma outra função para mostrar cada produto um por 
# um de forma organizada.
def exibir_produto(produtos):
    for chave, produto in produtos.items():
        print(f"{chave.capitalize}: {produto}")


def listar_todos(lista_produtos)
catalogo = [{}]
indice = 0
while True:
    nova_chave = input("Digite um nome para a nova chave ou 0 para finalizar: ").strip()
    if nova_chave == "0":
        print("Você finalizou o sistema!")
        break
    elif nova_chave.isdigit():
        print("Apenas o número zero é aceito neste controle")
    else:
        print(f"Nova chave de dicionário {nova_chave} cadastrada com sucesso!")
        valor = input(f"\nQual valor você quer agregar à {nova_chave}: ")
        print(f"Valor {valor} adicionado à chave {nova_chave} com sucesso!")
        catalogo[indice][nova_chave] = valor
        indice += 1
        catalogo.append({})
