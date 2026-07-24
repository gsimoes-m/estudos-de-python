# setdefault()

## O que faz

O método `setdefault()` verifica se uma chave existe em um dicionário.

- Se a chave existir, retorna seu valor atual.
- Se a chave não existir, cria a chave utilizando um valor padrão.

---

## Sintaxe

```python
dicionario.setdefault(chave, valor_padrao)
```

---

## Exemplo básico

```python
pessoa = {
    "nome": "Ana"
}

idade = pessoa.setdefault("idade", 20)

print(pessoa)
print(idade)
```

### Output

```
{'nome': 'Ana', 'idade': 20}

20
```

---

## Exemplo com chave existente

```python
pessoa = {
    "nome": "Ana",
    "idade": 25
}

idade = pessoa.setdefault("idade", 20)

print(idade)
```

### Output

```
25
```

A chave já existia, então o valor não foi alterado.

---

## Exemplo prático: contagem

```python
frutas = {}

lista = [
    "maçã",
    "banana",
    "maçã"
]

for fruta in lista:
    frutas[fruta] = frutas.setdefault(fruta, 0) + 1

print(frutas)
```

### Output

```
{
'maçã': 2,
'banana': 1
}
```

---

## Quando utilizar

Utilize quando precisar criar valores iniciais automaticamente caso uma chave ainda não exista.

---

## Observações

- Modifica o dicionário quando a chave não existe.
- Evita escrever verificações com `if`.
- Muito utilizado em contadores e agrupamentos.

---

## Erros comuns

Fazer:

```python
if chave not in dicionario:
    dicionario[chave] = 0
```

Funciona, mas pode ser substituído por:

```python
dicionario.setdefault(chave, 0)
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
