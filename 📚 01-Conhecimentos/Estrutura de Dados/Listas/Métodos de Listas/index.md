# index()

## O que faz

O método `index()` retorna a posição (índice) da primeira ocorrência de um elemento dentro da lista.

---

## Sintaxe

```python
lista.index(valor)
```

---

## Exemplo

```python
nomes = ["Ana", "João", "Carlos"]

posicao = nomes.index("João")

print(posicao)
```

### Output

```
1
```

---

## Quando utilizar

Quando precisar descobrir em qual posição um determinado elemento está armazenado.

---

## Observações

- Os índices começam em `0`.
- Retorna apenas a primeira ocorrência encontrada.
- Não modifica a lista.

---

## Erros comuns

Buscar um elemento que não existe.

```python
nomes.index("Pedro")
```

Resultado:

```
ValueError
```

---

## Veja também

- [[Listas]]
- [[📚 01-Conhecimentos/Estrutura de Dados/Listas/Métodos de Listas/count]]
- [[Métodos de Listas]]