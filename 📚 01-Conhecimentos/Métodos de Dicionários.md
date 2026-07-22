# Métodos de Dicionários

## O uso dos métodos de dicionários

Os métodos de dicionários facilitam a manipulação de chaves e valores.

## Setdefault()

Adiciona uma chave caso ela ainda não exista.

```python
dados = {}

dados.setdefault("idade", 20)

print(dados)
```

---

## Items()

Retorna as chaves e os valores do dicionário.

```python
dados = {
    "nome": "Gabriel",
    "idade": 18
}

for chave, valor in dados.items():
    print(chave, valor)
```

---

## Observações

- `setdefault()` evita sobrescrever uma chave existente.
- `items()` retorna chave e valor ao mesmo tempo.
