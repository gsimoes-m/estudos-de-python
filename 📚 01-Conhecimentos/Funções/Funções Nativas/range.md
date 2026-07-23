# range()

## O que faz

A função `range()` cria uma sequência de números.

Ela é muito utilizada junto com o laço `for`.

---

## Sintaxe

```python
range(início, fim, passo)
```

---

## Exemplo básico

```python
for numero in range(5):
    print(numero)
```

### Output

```
0
1
2
3
4
```

---

## Exemplo com início e fim

```python
for numero in range(1, 6):
    print(numero)
```

### Output

```
1
2
3
4
5
```

---

## Exemplo com passo

```python
for numero in range(0, 10, 2):
    print(numero)
```

### Output

```
0
2
4
6
8
```

---

## Quando utilizar

Quando precisar repetir uma ação uma quantidade determinada de vezes.

---

## Observações

- O último valor nunca é incluído.
- Gera uma sequência de números.
- Normalmente utilizado com `for`.

---

## Veja também

- [[For]]
- [[enumerate()]]
- [[Listas]]