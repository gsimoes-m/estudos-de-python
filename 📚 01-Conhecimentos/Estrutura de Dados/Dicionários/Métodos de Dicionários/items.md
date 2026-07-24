# items()

## O que faz

O método `items()` retorna todos os pares de chave e valor de um dicionário.

Cada item é retornado como uma tupla.

---

## Sintaxe

```python
dicionario.items()
```

---

## Exemplo

```python
pessoa = {
    "nome": "Ana",
    "idade": 20
}

print(pessoa.items())
```

### Output

```
dict_items([('nome', 'Ana'), ('idade', 20)])
```

---

## Utilizando com for

O uso mais comum é desempacotar chave e valor:

```python
for chave, valor in pessoa.items():
    print(chave, valor)
```

### Output

```
nome Ana
idade 20
```

---

## Quando utilizar

Quando precisar acessar simultaneamente a chave e o valor de cada elemento.

---

## Observações

- Retorna pares no formato `(chave, valor)`.
- É muito utilizado junto com `for`.
- Não modifica o dicionário.

---

## Erros comuns

Fazer:

```python
for item in pessoa.items():
    print(item)
```

e esperar duas variáveis.

O correto:

```python
for chave, valor in pessoa.items():
    print(chave, valor)
```

---

## Veja também

- [[Dicionários]]
- [[📚 01-Conhecimentos/Estrutura de Dados/Listas/Métodos de Listas/copy|copy]]
- [[get]]
- [[items]]
- [[keys]]
- [[📚 01-Conhecimentos/Estrutura de Dados/Listas/Métodos de Listas/pop|pop]]
- [[popitem]]
- [[setdefault]]
- [[values]]
- [[clear]]
