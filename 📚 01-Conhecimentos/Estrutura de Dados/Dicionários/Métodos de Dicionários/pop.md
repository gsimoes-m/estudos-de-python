# pop()

## O que faz

O método `pop()` remove um elemento da lista e retorna o valor removido.

Ele pode remover:

- o último elemento da lista (comportamento padrão);
- um elemento de uma posição específica utilizando seu índice.

---

# Sintaxe

```python
lista.pop()

lista.pop(indice)
```

---

# Removendo o último elemento

Quando nenhum índice é informado, o `pop()` remove o último item da lista.

## Exemplo

```python
nomes = ["Ana", "João", "Carlos"]

removido = nomes.pop()

print(removido)
print(nomes)
```

## Output

```
Carlos

['Ana', 'João']
```

---

# Removendo através do índice

Também é possível informar qual posição será removida.

## Exemplo

```python
nomes = ["Ana", "João", "Carlos"]

removido = nomes.pop(1)

print(removido)
print(nomes)
```

## Output

```
João

['Ana', 'Carlos']
```

---

# Retorno do método

Uma característica importante do `pop()` é que ele retorna o elemento removido.

Exemplo:

```python
numeros = [10, 20, 30]

valor = numeros.pop()

print(valor)
```

## Output

```
30
```

O valor removido pode ser armazenado em uma variável e utilizado posteriormente.

---

# Quando utilizar

Utilize `pop()` quando:

- precisar remover um elemento da lista;
- precisar utilizar o valor removido;
- trabalhar com estruturas que seguem lógica de pilha (stack).

Exemplo de pilha:

```
Entrada:

[1, 2, 3, 4]

pop()

Saída:

4
```

O último elemento inserido é o primeiro removido.

---

# Diferença entre pop() e remove()

## pop()

Remove pelo índice e retorna o valor:

```python
lista.pop(2)
```

---

## remove()

Remove pelo valor:

```python
lista.remove("Ana")
```

---

# Diferença entre pop() e del

## pop()

```python
valor = lista.pop()
```

Remove e retorna.

---

## del

```python
del lista[0]
```

Remove, mas não retorna o elemento.

---

# Erros comuns

## Remover índice inexistente

```python
lista = [1, 2, 3]

lista.pop(5)
```

Resultado:

```
IndexError
```

---

## Usar pop em uma lista vazia

```python
lista = []

lista.pop()
```

Resultado:

```
IndexError
```

---

# Observações

- Modifica a lista original.
- Retorna o elemento removido.
- Sem argumento remove o último elemento.
- Usa índices iniciando em `0`.

---

# Veja também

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
