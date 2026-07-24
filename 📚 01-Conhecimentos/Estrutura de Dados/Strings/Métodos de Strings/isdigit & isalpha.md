
## O que essas duas funções fazem?


ISDIGIT é usada para verificar se a string é um valor numérico ou não

Já por sua vez, o método ISALPHA verifica justamente o contrário, se dentro da string, existe somente valores alfabéticos

## Sintaxe

```python

string.isdigit()

string.isalpha()
```


## Exemplo

```python

username = "Roberto"

é_numero = username.isdigit()


########

código = 1234

é_letra = código.isalpha()

```



## Quando utilizar?

Usamos essas duas metodologias para verificar se uma string pode ser um valor númerico ou um valor gramatical, permitindo a criação de condições, verificação de senhas, etc.


## Veja também

[[Condições]]
[[Strings]]

