# pop()

## O que faz

O método `pop()` remove um elemento da lista e o retorna.

Caso nenhum índice seja informado, remove o último elemento.

---

## Sintaxe

```python
lista.pop()

lista.pop(indice)
```

---

## Exemplo

```python
nomes = ["Ana", "João", "Carlos"]

removido = nomes.pop()

print(removido)
print(nomes)
```

### Output

```
Carlos

['Ana', 'João']
```

---

## Quando utilizar

Quando for necessário remover um elemento da lista e ainda utilizar seu valor.

---

## Observações

- Retorna o elemento removido.
- Modifica a lista original.
- Pode receber um índice.

---

## Erros comuns

Remover um índice inexistente.

```python
lista.pop(10)
```

Resultado:

```
IndexError
```

---

## Veja também

- [[Listas]]
- [[remove()]]
- [[append()]]