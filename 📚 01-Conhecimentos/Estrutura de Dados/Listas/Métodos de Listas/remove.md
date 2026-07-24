# remove()

## O que faz

O método `remove()` remove o primeiro elemento encontrado com o valor informado.

---

## Sintaxe

```python
lista.remove(valor)
```

---

## Exemplo

```python
nomes = ["Ana", "João", "Carlos"]

nomes.remove("João")

print(nomes)
```

### Output

```
['Ana', 'Carlos']
```

---

## Quando utilizar

Quando você conhece o valor que deseja remover, mas não sabe sua posição.

---

## Observações

- Remove apenas a primeira ocorrência.
- Modifica a lista original.

---

## Erros comuns

Tentar remover um valor inexistente.

```python
lista.remove("Pedro")
```

Resultado:

```
ValueError
```

---

## Veja também

- [[Listas]]
- [[📚 01-Conhecimentos/Estrutura de Dados/Listas/Métodos de Listas/pop|pop]]
- [[📚 01-Conhecimentos/Estrutura de Dados/Listas/Métodos de Listas/count]]