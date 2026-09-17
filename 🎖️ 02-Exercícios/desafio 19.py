from rich import print, panel
from rich.panel import Panel


class Livro:
    def __init__(self, titulo, qt_paginas, pg_atual = 1):
        self.titulo = titulo
        self.qt_paginas = qt_paginas
        self.pg_atual = pg_atual
        painel = Panel(f"[red]Você está iniciando a leitura do livro: [/][yellow]{self.titulo}[/][red], que tem [/][bold blue] {self.qt_paginas} páginas [/]."
                       f"\n[red]Você está agora na página[/] [green]{self.pg_atual}[/]", style="blue", title="Iniciando Novo Livro")
        print(painel)

    def passar_pagina(self, avancar):
        if self.pg_atual == self.qt_paginas or avancar >= self.qt_paginas:
            painel = Panel(f"[red]Você terminou seu livro {self.titulo}[/] [green] de {self.qt_paginas} páginas[/]", title="Progresso do livro", style="yellow")
            print(painel)
        else:
            self.pg_atual += avancar
            progresso = (self.pg_atual / self.qt_paginas) * 100
            painel = Panel(f"[red]Você avançou {avancar} página(s) no seu livro[/] [green] {self.titulo}[/]\n[blue]Progresso Atual: [/] [green]{self.pg_atual}/{self.qt_paginas}[/]\nRepresentando {progresso:.2f}% do livro ",style="yellow", title='Progresso do Livro')
            print(painel)



l1 = Livro("Luziadas", 350)
l1.passar_pagina(349)




