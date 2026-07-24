# get()

## O que faz

O método `get()` busca um valor dentro de um dicionário através de uma chave.

A diferença para o acesso direto com `[]` é que ele não gera erro caso a chave não exista.

---

## Sintaxe

```python
dicionario.get(chave)

dicionario.get(chave, valor_padrao)
```

---

## Exemplo

```python
pessoa = {
    "nome": "Ana",
    "idade": 20
}

print(pessoa.get("nome"))
```

### Output

```
Ana
```

---

## Exemplo com chave inexistente

```python
pessoa = {
    "nome": "Ana"
}

print(pessoa.get("cidade"))
```

### Output

```
None
```

---

## Exemplo com valor padrão

```python
pessoa = {
    "nome": "Ana"
}

print(pessoa.get("cidade", "Não informado"))
```

### Output

```
Não informado
```

---

## Quando utilizar

Utilize quando precisar acessar informações de um dicionário sem correr o risco de gerar um erro caso a chave não exista.

---

## Observações

- Não modifica o dicionário.
- Retorna `None` quando a chave não existe.
- Permite definir um valor padrão.

---

## Erros comuns

Usar:

```python
pessoa["cidade"]
```

quando a chave pode não existir.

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
