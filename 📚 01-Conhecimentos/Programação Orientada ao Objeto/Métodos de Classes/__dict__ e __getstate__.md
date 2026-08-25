# Atributo __dict__ e método __getstate__ . Para que servem?

## O atributo __dict__

Serve para exigir o objeto em forma de dicionário, como por exemplo


```python

l1 = Lampada("azul", "2V")
print(l2.__dict__)


# Output #

{'cor': 'azul' , 'modelo' : '2V'}

```

Vale ressaltar que, "__dict __" é um atributo e, portanto, não leva parênteses