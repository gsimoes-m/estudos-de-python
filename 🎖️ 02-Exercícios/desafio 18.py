from rich import print
from rich.panel import Panel
from rich.text import Text

class Churrasco:
    titulo = "Resenha Máxima"
    def __init__(self, qt_pessoa):
        self.qt_pessoa = qt_pessoa

    def analisar(self):
        x = self.qt_pessoa
        consumo = x * 400
        custo = 82.40 * (consumo * 0.001)
        gasto_individual = custo / x
        conteudo = Text.from_markup (
            f"Para a [green]{self.titulo}[/], com uma quantidade de [red]{self.qt_pessoa}[/], serão necessárias [yellow]{consumo} gramas[/] de carne e o custo aproximado será de [bold blue]R${custo:.2f}[/]\nCada pessoa deverá pagar [bold red]R$ {gasto_individual}[/]", style="white")
        x = Panel(conteudo, title= 'Informações Gerais do Evento', style='yellow')
        print(x)


c2 = Churrasco(10)
c2.analisar()
