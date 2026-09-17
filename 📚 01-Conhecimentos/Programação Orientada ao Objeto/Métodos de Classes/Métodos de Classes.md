
São funções declaradas dentro de uma classe que pertencem e operam sobre a classe como um todo, e não sobre os objetos (instâncias) individuais geradas por ela.


## Do que se trata?

As funções de uma classe, por padrão do Python, operam com "self", que aponta para um objeto específico (o objeto da vez; o próprio objeto).

Existem métodos nativos do python, como por exemplo [[__dict__ e __getstate__|dict]] e [[__dict__ e __getstate__|getstate]], que podem ser definidos como funções dentro de um bloco de código. Porém, existem métodos que o próprio programador pode criar, como no exemplo de uma Lâmpada:

```python

def acender(self):
	self.status = "Acesa"
	
def apagar(self):
	self.status = "Apagada"

```


## Veja também:

[[Classes e Objetos]]
[[História das Classes]]
[[Métodos]]
[[Funções]]
