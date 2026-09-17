from pygments.styles.dracula import yellow
from rich import print
from rich.panel import Panel


class Livro:
    def __init__(self, qt_paginas, pg_atual = 0):
        self.qt_paginas = qt_paginas
        self.pg_atual = pg_atual

    def passar_pagina(self):
        if self.pg_atual == self.qt_paginas:
            painel = Panel(f"[red]Você terminou seu livro de[/] [green] {self.qt_paginas} páginas[/]", title="Progresso do livro", style="yellow")
            print(painel)
        else:
            self.pg_atual += 1
            progresso = (self.pg_atual / self.qt_paginas) * 100
            painel = Panel(f"[red]Você avançou uma página no seu livro [/]\n[blue]Progresso Atual: [/] [green]{self.pg_atual}/{self.qt_paginas}[/]\nRepresentando {progresso}% do livro ",style="yellow", title='Progresso do Livro')
            print(painel)



l1 = Livro(5,4)
l1.passar_pagina()
