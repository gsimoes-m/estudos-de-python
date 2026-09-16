# RICH

## O que é?

A biblioteca Rich é um compilado de implementações que visam embelezar e tornar dinâmico inúmeras funções nativas do python, como o print, por exemplo. 
Essa biblioteca permite também criar visuais complexos de modo dinâmico e facilitado.

## Como funciona?

### Print
Para um print mais embelezado, deve-se seguir da seguinte maneira:


```python

from rich import print

print("[red]Olá[/], [green]Mundo[/]!")
```


Neste exemplo, para alterar a cor de um item com a função "print", é necessário utilizar colchetes, com a cor desejada entre eles, como em [red], e então, replicar os colchetes com uma barra /
entre eles, para delimitar até aonde a cor escolhida irá ser determinada.

### Painéis
Agora, para a criação de um Painel de visualização agradável. Ao invés de:


---------------------
-                   --
-                   --
----------------------

Podemos fazer:

```python
from rich.panel import Panel

caixa = Panel("[white]Quem leu isso tem muita auraaaa![/]", style = "red", title = "Mensagem")
``` 

Com isso, temos um painel formatado na cor vermelha, decidio pelo 'style', com o título "Mensagem", decidido por 'title' e a mensagem, que é a primeira coisa a ser incrementada.
Portanto, a estrutura segue a seguinte ordem:

1- MENSAGEM PRINCIPAL
2- CONDIÇÕES DE FORMATAÇÃO


### Tabelas

Também é possível criar tabelas visuais, separadas por colunas e linhas, seguindo a seguinte estrutura:

```python
from rich import print
from rich.table import Table

tabela = Table(title = "Tabela de Preços")
tabela.add_column("Preço")
tabela.add_column("Nome")
tabela.add_row("Lápis", "R$1,50")
tabela.add_row("Borracha", "R$2,00")

```

## Veja também:


[[Classes e Objetos]]
[[Métodos de Classes]]


