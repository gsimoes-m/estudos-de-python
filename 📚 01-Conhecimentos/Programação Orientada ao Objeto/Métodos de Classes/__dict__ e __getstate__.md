# Atributo __dict__ e método __getstate__ . Para que servem?

## O atributo __dict__

Serve para exigir o objeto em forma de dicionário, como por exemplo.


```python

l1 = Lampada("azul", "2V")
print(l2.__dict__)


# Output #

{'cor': 'azul' , 'modelo' : '2V'}

```

Vale ressaltar que, "_ __ _dict_ _ _" é um atributo especial e, portanto, não leva parênteses


## O Método __getstate__

Exibe o estado do objeto, de modo semelhante ao dicionário.

```python

def __getstate__(self):
	return f"Estado : cor = {self.cor}, modelo = {self.modelo}"

l1 = Lampada("azul", "5V")
print(l1.__gestate__())

```

## A principal diferença

Enquanto o atributo ***dict*** **não pode ser customizado** e deve seguir exatamente o modelo de dicionário, o método ***gettstate*** pode seguir uma **personalização** qualquer desejada, podendo ser ajustado da forma mais agradável.