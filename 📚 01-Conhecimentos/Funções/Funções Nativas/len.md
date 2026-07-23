# len()

## O que faz

A função `len()` retorna a quantidade de elementos existentes dentro de um objeto.

Ela pode ser utilizada em:

- listas
- strings
- tuplas
- dicionários

---

## Sintaxe

```python
len(objeto)
```

---

## Exemplo com lista

```python
nomes = ["Ana", "João", "Carlos"]

quantidade = len(nomes)

print(quantidade)
```

### Output

```
3
```

---

## Exemplo com string

```python
nome = "Python"

print(len(nome))
```

### Output

```
6
```

---

## Exemplo com dicionário

```python
pessoa = {
    "nome": "Ana",
    "idade": 20
}

print(len(pessoa))
```

### Output

```
2
```

---

## Quando utilizar

Quando precisar descobrir o tamanho ou quantidade de elementos de uma estrutura.

---

## Observações

- Retorna sempre um número inteiro.
- Não modifica o objeto.
- É muito utilizado em loops.

---

## Veja também

- [[Listas]]
- [[Dicionários]]
- [[For]]
- [[While]]