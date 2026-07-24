# copy()

## O que faz

O método `copy()` cria uma cópia superficial de uma lista.

Ele permite criar uma nova lista independente da original.

---

## Sintaxe

```python
nova_lista = lista.copy()
```

---

## Exemplo

```python
nomes = ["Ana", "João"]

copia = nomes.copy()

copia.append("Carlos")

print(nomes)
print(copia)
```

### Output

```
['Ana', 'João']

['Ana', 'João', 'Carlos']
```

---

## Quando utilizar

Quando precisar duplicar uma lista sem alterar a lista original.

---

## Observações

- Cria uma nova lista.
- Alterações em uma lista não afetam a outra.
- É diferente de apenas copiar a referência.

---

## Erros comuns

Confundir com atribuição:

```python
copia = nomes
```

Nesse caso, ambas apontam para a mesma lista.

O correto:

```python
copia = nomes.copy()
```

---

## Veja também

- [[Listas]]
- [[Métodos de Listas]]
- [[Dicionários]]