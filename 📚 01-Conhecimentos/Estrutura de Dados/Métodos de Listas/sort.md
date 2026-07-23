# sort()

## O que faz

O método `sort()` organiza os elementos da lista em ordem crescente.

Também pode ordenar em ordem decrescente.

---

## Sintaxe

```python
lista.sort()

lista.sort(reverse=True)
```

---

## Exemplo

```python
numeros = [5, 1, 8, 3]

numeros.sort()

print(numeros)
```

### Output

```
[1, 3, 5, 8]
```

---

## Exemplo (Ordem Decrescente)

```python
numeros = [5, 1, 8, 3]

numeros.sort(reverse=True)

print(numeros)
```

### Output

```
[8, 5, 3, 1]
```

---

## Quando utilizar

Quando for necessário organizar os elementos de uma lista.

---

## Observações

- Modifica a lista original.
- Funciona com números e textos.
- Utilize `reverse=True` para ordem decrescente.

---

## Erros comuns

Misturar tipos incompatíveis.

```python
lista = [1, "Ana", 5]

lista.sort()
```

Resultado:

```
TypeError
```

---

## Veja também

- [[Listas]]
- [[reverse()]]
- [[index()]]