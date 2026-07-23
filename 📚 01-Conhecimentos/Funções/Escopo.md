# Escopo

## O que é escopo

Escopo define onde uma variável pode ser acessada dentro do programa.

---

# Escopo Local

Variável criada dentro de uma função.

```python
def teste():
    nome = "Ana"

teste()

print(nome)
```

Resultado:

```
NameError
```

---

# Escopo Global

Variável criada fora de funções.

```python
nome = "Ana"

def mostrar():
    print(nome)
```

---

## Observações

- Variáveis locais existem apenas dentro da função.
- Variáveis globais podem ser acessadas em diferentes partes do código.

---

## Veja também

- [[Funções]]
- [[def]]