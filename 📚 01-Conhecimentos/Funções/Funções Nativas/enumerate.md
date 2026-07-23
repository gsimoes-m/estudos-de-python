# enumerate()

## O que faz

A função `enumerate()` permite percorrer uma sequência recebendo simultaneamente:

- índice
- valor

Ela facilita quando precisamos saber a posição de cada elemento.

---

## Sintaxe

```python
enumerate(sequência)
```

---

## Exemplo

```python
nomes = [
    "Ana",
    "João",
    "Carlos"
]

for indice, nome in enumerate(nomes):
    print(indice, nome)
```

### Output

```
0 Ana
1 João
2 Carlos
```

---

## Definindo índice inicial

```python
for indice, nome in enumerate(nomes, start=1):
    print(indice, nome)
```

### Output

```
1 Ana
2 João
3 Carlos
```

---

## Quando utilizar

Quando precisar percorrer uma lista e também acessar a posição dos elementos.

---

## Observações

- Retorna pares de índice e valor.
- É muito utilizado com listas.
- Internamente trabalha com tuplas.

---

## Veja também

- [[For]]
- [[Listas]]
- [[Tuplas]]
- [[range()]]