

## O que faz?

A função Strip serve para cortar fora espaços em caracteres indesejados de uma string em suas extremidades, como por exemplo os espaços em branco de " 0 ".

## Sintaxe

```python
string.strip()
```


## Exemplos

```python
username = " Roberto Carlos "
print(username.strip())

# OUTPUT

Roberto Carlos
```

o método .strip() também pode ser usado para remover letras que se encontram nas extremidades de uma string, da seguinte maneira: 

```python
texto = "azxyz-olá-xyz"
resultado = texto.strip("axyz)

print(resultado)

#Output

"-olá-"
```



## Veja também

[[Condições]]
[[Strings]]

