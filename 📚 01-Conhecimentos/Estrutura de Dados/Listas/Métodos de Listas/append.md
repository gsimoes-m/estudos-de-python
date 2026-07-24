# append()

## O que faz

O método `append()` adiciona um novo elemento ao final da lista.

A lista original é modificada.

---

## Sintaxe

```python
lista.append(valor)
```

---

## Exemplo

```python
nomes = ["Ana", "João"]

nomes.append("Carlos")

print(nomes)
```

### Output

```
['Ana', 'João', 'Carlos']
```

---

## Quando utilizar

Utilize `append()` quando precisar adicionar um novo elemento ao final da lista.

É um dos métodos mais utilizados em Python.

---

## Observações

- Adiciona apenas um elemento por chamada.
- Modifica a lista original.
- Não retorna uma nova lista.

---

## Erros comuns

❌ Esquecer que o método altera a lista.

```python
nomes.append("Carlos")
```

e não

```python
nomes = nomes.append("Carlos")
```

Pois `append()` retorna `None`.

---

## Veja também

- [[Listas]]
- [[Métodos de Listas]]
- [[insert]]
- [[📚 01-Conhecimentos/Estrutura de Dados/Listas/Métodos de Listas/pop|pop]]