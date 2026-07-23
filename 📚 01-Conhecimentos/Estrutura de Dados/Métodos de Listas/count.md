# count()

## O que faz

O método `count()` retorna quantas vezes um determinado elemento aparece dentro da lista.

---

## Sintaxe

```python
lista.count(valor)
```

---

## Exemplo

```python
numeros = [1, 2, 2, 3, 2]

quantidade = numeros.count(2)

print(quantidade)
```

### Output

```
3
```

---

## Quando utilizar

Quando precisar contar ocorrências de um determinado valor dentro de uma lista.

---

## Observações

- Não modifica a lista.
- Retorna um número inteiro.
- Considera todos os elementos da lista.

---

## Erros comuns

Confundir `count()` com `index()`.

```python
lista.index(2)
```

Retorna a posição.

```python
lista.count(2)
```

Retorna a quantidade de vezes que aparece.

---

## Veja também

- [[Listas]]
- [[index()]]
- [[Métodos de Listas]]