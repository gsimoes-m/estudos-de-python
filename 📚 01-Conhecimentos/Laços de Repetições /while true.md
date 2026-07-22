# While True

## O uso de While True

Usado para criar um loop infinito, normalmente encerrado com `break`.

## Sintaxe

```python
while True:
    ...
```

## EXEMPLO:

```python
while True:
    senha = input("Digite a senha: ")

    if senha == "1234":
        print("Acesso permitido.")
        break

    print("Senha incorreta.")
```

## Observações

- O laço nunca termina sozinho.
- Para sair do loop utiliza-se normalmente o `break`.
- Muito usado em menus e sistemas de login.
