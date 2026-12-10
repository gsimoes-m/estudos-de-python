
O método super() é utilizado para inicializar, dentro de uma **subclasse**, o chamamento do construtor __init__ da classe pai, **superclasse**

## Como funciona?

```python

class Animal:
    def __init__(self, especie):
        self.especie = especie

class Cachorro(Animal):
    def __init__(self, nome):
        super().__init__("Canino")  # inicializa `self.especie` na classe pai
        self.nome = nome              # adiciona o atributo da classe filha

```
