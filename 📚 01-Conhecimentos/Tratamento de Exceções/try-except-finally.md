# Try / Except / Finally

## O uso de Try, Except e Finally

Usado para tratar erros e impedir que o programa seja encerrado inesperadamente.

## Sintaxe

```python
try:
    ...

except:
    ...

finally:
    ...
```

## EXEMPLO:

```python
try:
    numero = int(input("Digite um número: "))
    print(10 / numero)

except ZeroDivisionError:
    print("Não é possível dividir por zero.")

except ValueError:
    print("Digite apenas números.")

finally:
    print("Programa encerrado.")
```

## Observações

- `try` tenta executar o código.
- `except` executa caso ocorra um erro.
- `finally` sempre será executado.
- É possível utilizar vários `except`.


## Veja também

[[continue]]
[[for]]
