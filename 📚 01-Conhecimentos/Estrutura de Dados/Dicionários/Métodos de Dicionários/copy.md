# copy()

## O que faz

O método `copy()` cria uma cópia superficial de um dicionário.

Ele permite criar um novo dicionário independente do original.

---

## Sintaxe

```python
novo_dicionario = dicionario.copy()
```

---

## Exemplo

```python
pessoa = {
    "nome": "Ana",
    "idade": 20
}

copia = pessoa.copy()

copia["nome"] = "João"

print(pessoa)
print(copia)
```

### Output

```
{'nome': 'Ana', 'idade': 20}

{'nome': 'João', 'idade': 20}
```

---

## Quando utilizar

Quando precisar duplicar um dicionário sem alterar o original.

---

## Observações

- Cria um novo objeto.
- Alterações simples não afetam o original.
- É diferente de atribuição direta.

---

## Erros comuns

Fazer:

```python
copia = pessoa
```

Nesse caso, ambos apontam para o mesmo dicionário.

O correto:

```python
copia = pessoa.copy()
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
