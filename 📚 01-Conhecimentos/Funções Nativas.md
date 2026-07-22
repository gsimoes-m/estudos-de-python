# Funções Nativas

## O uso das funções nativas

São funções que já existem no Python e podem ser utilizadas sem importar módulos.

## Len()

Retorna a quantidade de elementos.

```python
nomes = ["Ana", "João", "Carlos"]

print(len(nomes))
```

---

## Enumerate()

Percorre uma lista retornando o índice e o valor.

```python
nomes = ["Ana", "João", "Carlos"]

for indice, nome in enumerate(nomes):
    print(indice, nome)
```

---

## Observações

- `len()` retorna o tamanho de listas, strings, tuplas e dicionários.
- `enumerate()` facilita acessar o índice e o valor ao mesmo tempo.
