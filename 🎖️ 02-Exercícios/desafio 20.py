from rich import print
from rich.panel import Panel

class Gamer:
    def __init__(self, nome, nick, jogos = []):
        self.nome = nome
        self.nick = nick
        self.jogos = []

    def add_favorito(self, jogo):
        self.jogos.append(jogo)
        self.jogos.sort()


    def ficha(self):
        texto = ""
        for jogo in self.jogos:
            texto += f"{jogo}\n"
        painel = Panel(f"[purple]Ficha de[/] [green]{self.nome}[/] \n[yellow]Jogos favoritos:[/] [blue]\n{texto}[/]", title=f"Cartão de {self.nick}", style="red", width=40)
        print(painel)


g1 = Gamer('Gabriel', 'Herogab09')
g1.add_favorito('Minecraft')
g1.add_favorito('Fortnite')
g1.add_favorito('Csgo')
g1.add_favorito('Sea of Thieves')
g1.ficha()
