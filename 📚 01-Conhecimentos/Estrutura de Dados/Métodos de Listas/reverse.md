# reverse()

## O que faz

O método `reverse()` inverte a ordem dos elementos de uma lista.

O primeiro elemento passa a ser o último, e o último passa a ser o primeiro.

---

## Sintaxe

```python
lista.reverse()
```

---

## Exemplo

```python
nomes = ["Ana", "João", "Carlos"]

nomes.reverse()

print(nomes)
```

### Output

```
['Carlos', 'João', 'Ana']
```

---

## Quando utilizar

Utilize quando precisar inverter a sequência atual dos elementos de uma lista.

---

## Observações

- Modifica a lista original.
- Não cria uma nova lista.
- Não realiza ordenação, apenas inverte a posição dos elementos.

---

## Erros comuns

Confundir `reverse()` com `sort()`.

```python
lista.sort()
```

Organiza os elementos.

```python
lista.reverse()
```

Apenas inverte a ordem.

---

## Veja também

- [[Listas]]
- [[sort()]]
- [[Métodos de Listas]]