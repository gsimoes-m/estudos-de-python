# keys()

## O que faz

O método `keys()` retorna todas as chaves existentes dentro de um dicionário.

---

## Sintaxe

```python
dicionario.keys()
```

---

## Exemplo

```python
pessoa = {
    "nome": "Ana",
    "idade": 20,
    "cidade": "São Paulo"
}

print(pessoa.keys())
```

### Output

```
dict_keys(['nome', 'idade', 'cidade'])
```

---

## Utilizando com for

```python
for chave in pessoa.keys():
    print(chave)
```

### Output

```
nome
idade
cidade
```

---

## Quando utilizar

Quando precisar percorrer ou consultar apenas as chaves de um dicionário.

---

## Observações

- Retorna uma visão dinâmica das chaves.
- Não altera o dicionário.
- Pode ser utilizado diretamente em loops.

---

## Erros comuns

Confundir chave com valor.

```python
for item in pessoa.keys():
```

Retorna:

```
nome
idade
cidade
```

Não retorna:

```
Ana
20
São Paulo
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
