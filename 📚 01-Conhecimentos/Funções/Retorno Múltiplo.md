
## O que é?

É o retorno de duas ou mais informações de uma mesma função.
## Sintaxe


```python
return valor1, valor2
```


## Exemplo

```python
def calcular_imposto(valor):
	if valor <= 1500:
		imposto = 0.20
	elif valor <= 2000:
		imposto = 0.25
	return valor, imposto
```



## Quando Utilizar?

Utilizamos o retorno múltiplo quando temos, dentro de uma mesma função, a presença de duas variáveis, ou dois parâmetros e queremos retorná-los de forma ambígua para futura utilização e ou manipulação.


## Veja também

- [[def]]
- [[Funções]]
- [[Funções sem Retorno]]
- [[Parâmetros]]
- [[Return]]
