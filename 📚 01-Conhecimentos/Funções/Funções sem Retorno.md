# Retorno Múltiplo

## O que é

Uma função pode retornar vários valores simultaneamente.

Python automaticamente cria uma tupla.

---

## Exemplo

```python
def calcular(valor):

    dobro = valor * 2
    metade = valor / 2

    return dobro, metade


resultado = calcular(10)

print(resultado)
```

### Output

```
(20, 5)
```

---

## Desempacotamento

```python
dobro, metade = calcular(10)

print(dobro)
```

### Output

```
20
```

---

## Veja também

- [[Return]]
- [[Tuplas]]