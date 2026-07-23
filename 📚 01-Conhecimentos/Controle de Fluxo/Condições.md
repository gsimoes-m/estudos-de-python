# Condições

## O uso das condições

As estruturas condicionais permitem executar diferentes blocos de código de acordo com o resultado de uma condição.

Em Python, utilizamos `if`, `elif` e `else`.

---

## Sintaxe

```python
if condição:
    ...

elif outra_condição:
    ...

else:
    ...
```

---

## Exemplo

```python
preco = float(input("Digite o preço: "))

if preco > 2000:
    imposto = 0.40

elif preco > 1500:
    imposto = 0.20

else:
    imposto = 0

print(preco + (preco * imposto))
```

### Output

```
Digite o preço: 1800
2160.0
```

---

## Observações

- `if` executa quando a condição é verdadeira.
- `elif` testa novas condições.
- `else` executa quando nenhuma condição é verdadeira.
- A ordem das condições influencia o resultado.

---

## Veja também

- [[Variáveis]]
- [[Tipos de Dados]]
- [[Conversão de Tipos]]
- [[Input]]
- [[For]]
- [[While]]