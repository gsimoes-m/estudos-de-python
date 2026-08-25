# Docstring, o que é e para que serve?

O método DocString é muito utilizado para documentar e acrescentar informações sobre o funcionamento de um bloco de código, como por exemplo as classes. Diante disso, é adicionado um "manual" para que, quem chegue a ler, possa entender o funcionamento e requisitos para executar aquela classe.

# Como funciona?

É feito logo abaixo da criação de uma classe e é separada por """, como no exemplo:

```python

class Lampada():
    """ Representa uma lâmpada residencial simples.

    Pode mudar de cor, acender ou apagar. 
    """

    def __init__(self, cor = "branca"):
        self.cor = cor
        self.ligada = False
    
    def acender(self):
        self.cor = "branca"
        self.ligada = True

    def apagar(self):
        self.cor = "preta"
        self.ligada = False

print("Documentação da classe") 
print(Lampada.__doc__)   

```