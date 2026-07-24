# values()

## O que faz

O método `values()` retorna todos os valores armazenados dentro de um dicionário.

---

## Sintaxe

```python
dicionario.values()
```

---

## Exemplo

```python
pessoa = {
    "nome": "Ana",
    "idade": 20
}

print(pessoa.values())
```

### Output

```
dict_values(['Ana', 20])
```

---

## Utilizando com for

```python
for valor in pessoa.values():
    print(valor)
```

### Output

```
Ana
20
```

---

## Quando utilizar

Quando precisar acessar apenas os dados armazenados, ignorando as chaves.

---

## Observações

- Não modifica o dicionário.
- Retorna somente os valores.
- Pode ser usado em loops.

---

## Erros comuns

Usar `values()` quando precisa saber qual informação pertence a qual chave.

Nesse caso utilize:

```python
items()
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
