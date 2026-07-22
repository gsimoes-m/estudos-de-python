# Lambda

## O uso de Lambda

A `lambda` é utilizada para criar funções anônimas (funções sem nome), geralmente quando a função será utilizada apenas uma vez.

## Sintaxe

```python
lambda parâmetros: expressão
```

## EXEMPLO:

```python
soma = lambda x, y: x + y

print(soma(10, 20))
```

## EXEMPLO 2:

```python
quadrado = lambda x: x ** 2

print(quadrado(5))
```

## EXEMPLO 3:

```python
nomes = ["Carlos", "Ana", "Bruno"]

nomes.sort(key=lambda nome: len(nome))

print(nomes)
```

## Observações

- A `lambda` cria funções sem utilizar o `def`.
- É recomendada para funções simples e curtas.
- Pode receber um ou mais parâmetros.
- Sempre retorna o resultado da expressão automaticamente.
- Muito utilizada com funções como `sort()`, `sorted()`, `filter()` e `map()`.
