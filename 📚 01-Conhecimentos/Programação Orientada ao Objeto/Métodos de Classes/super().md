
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

É criada a superclasse "Animal", que possui como atributo "Espécie";
A subclasse "Cachorro" é criada e herda o atributo "Espécie" da superclasse, por meio de:
```python
super().__init__("Canino")
```

Com isso, ao declarar a class "Cachorro" sendo herdeira de "Animal", quando é inicializado a superclasse, ela associa a string "Canino" ao atributo "Espécie"