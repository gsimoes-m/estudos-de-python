# Operadores Lógicos

## O uso dos operadores lógicos

Os operadores lógicos permitem combinar ou inverter condições.

São muito utilizados em estruturas condicionais e laços de repetição.

---

## Operadores

| Operador | Significado |
|----------|-------------|
| `and` | Todas as condições devem ser verdadeiras |
| `or` | Pelo menos uma condição deve ser verdadeira |
| `not` | Inverte o resultado da condição |

---

## Exemplo

```python
idade = 20
possui_carteira = True

if idade >= 18 and possui_carteira:
    print("Pode dirigir")
```

### Output

```
Pode dirigir
```

---

## Observações

- `and` retorna `True` quando todas as condições são verdadeiras.
- `or` retorna `True` quando pelo menos uma condição é verdadeira.
- `not` inverte o resultado de uma condição.

---

## Veja também

- [[Condições]]
- [[Operadores de Comparação]]
- [[If]]
- [[While]]