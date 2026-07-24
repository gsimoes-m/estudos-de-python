# popitem()

## O que faz

O método `popitem()` remove e retorna o último item inserido no dicionário.

O item removido é retornado como uma tupla contendo:

```
(chave, valor)
```

---

## Sintaxe

```python
dicionario.popitem()
```

---

## Exemplo

```python
pessoa = {
    "nome": "Ana",
    "idade": 20,
    "cidade": "São Paulo"
}

removido = pessoa.popitem()

print(removido)
print(pessoa)
```

### Output

```
('cidade', 'São Paulo')

{'nome': 'Ana', 'idade': 20}
```

---

## Quando utilizar

Utilize quando precisar remover o último elemento adicionado ao dicionário.

---

## Observações

- Remove permanentemente o item.
- Retorna uma tupla.
- Não recebe parâmetros.

---

## Erros comuns

Utilizar em um dicionário vazio.

```python
dados = {}

dados.popitem()
```

Resultado:

```
KeyError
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
