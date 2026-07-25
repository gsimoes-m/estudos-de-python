# Continue

## O uso do continue

O `continue` interrompe apenas a iteração atual do laço e inicia a próxima.

---

## Exemplo

```python
for numero in range(5):

    if numero == 2:
        continue

    print(numero)
```

### Output

```
0
1
3
4
```

---

## Observações

- Não encerra o laço.
- Apenas ignora a iteração atual.

---

## Veja também

- [[Break]]
- [[For]]
- [[While]]
- [[try-except-finally]]
