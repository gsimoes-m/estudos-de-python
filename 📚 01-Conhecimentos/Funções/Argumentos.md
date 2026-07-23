# Argumentos

## O que são argumentos

Argumentos são os valores enviados para uma função durante sua chamada.

---

## Exemplo

```python
def apresentar(nome):
    print(nome)

apresentar("João")
```

Neste caso:

```python
"João"
```

é o argumento enviado.

---

## Tipos de argumentos

### Posicionais

```python
soma(10, 5)
```

A posição define o valor.

---

### Nomeados

```python
soma(
    b=5,
    a=10
)
```

O nome define o valor.

---

## Veja também

- [[Parâmetros]]
- [[def]]