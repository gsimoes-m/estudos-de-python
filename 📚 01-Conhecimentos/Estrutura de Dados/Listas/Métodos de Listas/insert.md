# insert()

## O que faz

O método `insert()` adiciona um elemento em uma posição específica da lista.

Os elementos seguintes são deslocados para a direita.

---

## Sintaxe

```python
lista.insert(indice, valor)
```

---

## Exemplo

```python
nomes = ["Ana", "Carlos"]

nomes.insert(1, "João")

print(nomes)
```

### Output

```
['Ana', 'João', 'Carlos']
```

---

## Quando utilizar

Utilize quando precisar inserir um elemento em uma posição específica da lista.

---

## Observações

- O índice começa em `0`.
- Modifica a lista original.
- Não substitui elementos, apenas insere.

---

## Erros comuns

Confundir `insert()` com atribuição.

```python
lista[1] = valor
```

Substitui.

```python
lista.insert(1, valor)
```

Insere um novo elemento.

---

## Veja também

- [[Listas]]
- [[append]]
- [[📚 01-Conhecimentos/Estrutura de Dados/Listas/Métodos de Listas/pop]]
