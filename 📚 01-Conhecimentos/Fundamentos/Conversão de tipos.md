# Conversão de Tipos

## O uso da conversão de tipos

A conversão permite transformar um valor de um tipo para outro.

É muito utilizada com dados recebidos pelo `input()`.

---

## Funções

| Função | Conversão |
|---------|-----------|
| `int()` | Inteiro |
| `float()` | Decimal |
| `str()` | Texto |
| `bool()` | Booleano |

---

## Exemplo

```python
idade = int(input("Digite sua idade: "))

print(type(idade))
```

### Output

```
Digite sua idade: 20

<class 'int'>
```

---

## Observações

- `input()` sempre retorna uma `str`.
- Converta o valor antes de realizar cálculos.

---

## Veja também

- [[Tipos de Dados]]
- [[Input]]
- [[int]]
- [[float]]
- [[📚 01-Conhecimentos/Fundamentos/Tipos de Dados/str]]
- [[bool]]
