# O Método __str__ 

Esse método tem por padrão mostrar apenas o endereçamento do objeto em seu respectivo local na memória.

Porém, ao longo da evolução do aprendizado em POO, é possível tornar esse método em uma função simples, que substitui uma função que aplica o "print()" por apenas um "print()" comum
## Veja como, ainda pensando no código da Lâmpada:

```python

def __str__(self):
    return f"Lampada de cor {self.cor} e modelo {self.modelo}"

l2 = Lampada("azul", "5V")
print(l2)

```