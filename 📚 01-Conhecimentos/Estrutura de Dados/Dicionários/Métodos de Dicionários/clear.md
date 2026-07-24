# clear()

## O que faz

O método `clear()` remove todos os elementos de um dicionário.

Após sua execução, o dicionário continua existindo, porém vazio.

---

## Sintaxe

```python
dicionario.clear()
```

---

## Exemplo

```python
usuario = {
    "nome": "Carlos",
    "idade": 30
}

usuario.clear()

print(usuario)
```

### Output

```
{}
```

---

## Quando utilizar

Quando precisar apagar todos os dados armazenados em um dicionário.

---

## Observações

- Modifica o dicionário original.
- Não remove a variável.
- Não retorna nenhum valor.

---

## Erros comuns

Confundir:

```python
del dicionario
```

com:

```python
dicionario.clear()
```

Diferença:

```python
clear()
```

Remove os dados.

```python
del
```

Remove a própria variável.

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
