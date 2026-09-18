from rich import print


class Caneta:
    tampa = True
    def __init__(self, cor):
         self.cor = cor


    def destampar(self):
        self.tampa = False
    
    def tampar(self):
        self.tampa = True

    def escrever(self, texto):
        if self.tampa == False:
            cor_ajustada = str(self.cor).lower()
            try:
                if cor_ajustada == 'azul':
                    print(f"[blue]{texto}[/]")

                elif cor_ajustada == 'vermelho':
                    print(f"[red]{texto}[/]")

                elif cor_ajustada == 'amarelo':
                    print(f"[yellow]{texto}[/]")

                elif cor_ajustada == 'verde':
                    print(f"[green]{texto}[/]")

                else:
                    print("Cores disponíveis: \nAzul\nVermelho\nVerde\nAmarelo")
            finally:
                return 0

        else:
            cor_ajustada = str(self.cor).lower()
            texto = "caneta"
            if cor_ajustada == "azul":
                print(f"A [blue]{texto}[/] está tampada!")

            elif cor_ajustada == "vermelho":
                print(f"A [red]{texto}[/] está tampada!")

            elif cor_ajustada == "amarelo":
                print(f"A [yellow]{texto}[/] está tampada!")

            elif cor_ajustada == "verde":
                print(f"A [green]{texto}[/] está tampada!")

    def quebrar_linha(self, quantia):
        texto = f''
        while quantia > 0:
            print(texto)
            quantia -= 1


c1 = Caneta('Azul')
c1.escrever('Bomdia Pessoal')

c2 = Caneta('Vermelho')
c2.destampar()
c2.quebrar_linha(3)
c2.escrever('Venho anunciar')

c3 = Caneta('Amarelo')
c3.escrever('67777')

c4 = Caneta('Verde')
c4.quebrar_linha(2)
c4.destampar()
c4.escrever('A RESENHA MAXIMA!!!!!')
