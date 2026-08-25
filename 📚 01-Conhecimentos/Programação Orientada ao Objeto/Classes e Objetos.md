
# O que são classes?

Uma classe é o formato a ser seguido sempre que houver a necessidade da criação de um objeto de mesmo, tipo, característica ou comportamento.

# O que são objetos?

Tudo é um objeto em OOP. Isso significa que cada dado, seja um número, um texto ou uma função, é uma instância de uma classe. Cada objeto tem um tipo, valor e um identificador único em memória, além de poder ter **MÉTODOS** e **ATRIBUTOS** associados à ele.

# Diagrama de Classes - UML


|      Nome Classe       |
| :--------------------: |
|    Características     |
| Coisas que posso fazer |
|                        |


em que 
Características - > **Atributos**
Coisas que posso fazer - > **Métodos**

### EXEMPLO

| Biscoito                                   |
| :----------------------------------------- |
| + tamanho<br>+ peso<br>+massa              |
| + cozinhar()<br>+ comer()<br>+ confeitar() |

# Estrutura Básica no Código

```python
# Declaração de Classes

class Lampada:
    def __init__(self):
        self.modelo = " "
        self.cor = " "
    
# Método de Instância

    def acender(self):
        self.cor = "branca"
    
    def apagar(self):

# Declaração de Objetos

l1 = Lampada()
l1.modelo = "15V"
	
```


# Melhorando Classes

Uma classe avançada e bem organizada tem como principal característica, a criação de parâmetros junto do método self

```python
# Declaração de Classe

class Lampada:
    def __init__(self,cor = " ",modelo = " "):
        self.cor = cor
        self.modelo = modelo

# Métodos de Instância

    def acender(self):
        self.cor = "branco"

    def apagar(self):
        self.cor = "preto"

# Declaração de objetos

    l1 = Lampada("azul", "5V")
    
```

Dessa maneira, o código fica muito mais limpo e agradável do que o primeiro exemplo.


# Veja também

- [[Vantagens da OOP]]
- [[Diferença entre OOP, OOAD E UML]]
- [[História das Classes]]
- [[Funções]]
- [[Métodos de Classes]]
- [[def]]
- [[Retorno Múltiplo]]
- [[Return]]
- [[Atributos Especiais]]
- [[Métodos]]
- [[Parâmetros]]
- [[Argumentos]]
 

