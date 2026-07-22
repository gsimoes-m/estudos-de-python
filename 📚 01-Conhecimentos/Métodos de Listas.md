# Métodos de Listas

## O uso dos métodos de listas

Os métodos de listas permitem adicionar, remover, organizar e consultar elementos de uma lista.

## Append()

Adiciona um elemento ao final da lista.

```python
nomes = ["Ana", "João"]

nomes.append("Carlos")

print(nomes)
```

---

## Insert()

Insere um elemento em uma posição específica.

```python
nomes = ["Ana", "João"]

nomes.insert(1, "Carlos")

print(nomes)
```

---

## Pop()

Remove um elemento da lista.

```python
nomes = ["Ana", "João", "Carlos"]

nomes.pop()

print(nomes)
```

---

## Sort()

Organiza os elementos da lista em ordem crescente.

```python
numeros = [5, 2, 8, 1]

numeros.sort()

print(numeros)
```

---

## Reverse()

Inverte a ordem da lista.

```python
nomes = ["Ana", "João", "Carlos"]

nomes.reverse()

print(nomes)
```

---

## Index()

Retorna a posição de um elemento.

```python
nomes = ["Ana", "João", "Carlos"]

print(nomes.index("João"))
```

---

## Count()

Conta quantas vezes um elemento aparece.

```python
numeros = [1, 2, 2, 3, 2]

print(numeros.count(2))
```

---

## Observações

- `append()` adiciona um elemento ao final.
- `insert()` adiciona em uma posição específica.
- `pop()` remove um elemento.
- `sort()` organiza em ordem crescente.
- `reverse()` inverte a ordem.
- `index()` retorna a posição.
- `count()` conta as ocorrências de um elemento.
