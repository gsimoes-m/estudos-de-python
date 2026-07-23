# EAFP vs LBYL

## O que são

EAFP e LBYL são duas formas diferentes de lidar com situações que podem gerar erros em um programa.

Elas representam duas filosofias de programação:

- **EAFP** → Tentar primeiro e tratar o erro depois.
- **LBYL** → Verificar antes se algo pode dar errado.

Python utiliza principalmente a abordagem **EAFP**.

---

# EAFP

## Easier to Ask Forgiveness than Permission

"É mais fácil pedir perdão do que permissão."

A ideia é:

1. Tentar executar uma operação.
2. Caso ocorra um problema, tratar a exceção.

---

## Exemplo

```python
try:
    numero = int(input("Digite um número: "))

except ValueError:
    print("Valor inválido")
```

### Funcionamento

O programa tenta converter o valor.

Se funcionar:

```
Conversão realizada
```

Se falhar:

```
Valor inválido
```

---

## Vantagens do EAFP

- Código mais limpo.
- Evita várias verificações antes da execução.
- Combina muito bem com `try` e `except`.
- É o estilo recomendado em Python.

---

# LBYL

## Look Before You Leap

"Olhe antes de saltar."

A ideia é:

1. Verificar se uma operação é segura.
2. Executar somente depois da confirmação.

---

## Exemplo

```python
idade = input("Digite sua idade: ")

if idade.isdigit():
    idade = int(idade)

    print(idade)

else:
    print("Valor inválido")
```

### Funcionamento

Antes de converter, o programa verifica se o valor contém apenas números.

---

## Vantagens do LBYL

- Pode evitar algumas exceções.
- Pode ser mais fácil de entender em casos simples.
- Útil quando a verificação é barata e clara.

---

# Comparação

| EAFP | LBYL |
|---|---|
| Tenta executar primeiro | Verifica antes |
| Usa exceções | Usa condições |
| Mais comum em Python | Mais comum em algumas outras linguagens |
| Código geralmente menor | Pode gerar mais verificações |

---

# Exemplo comparativo

## LBYL

```python
dados = {
    "nome": "Ana"
}

if "idade" in dados:
    print(dados["idade"])

else:
    print("Idade não encontrada")
```

---

## EAFP

```python
dados = {
    "nome": "Ana"
}

try:
    print(dados["idade"])

except KeyError:
    print("Idade não encontrada")
```

---

# Quando utilizar cada um

## Utilize EAFP quando:

- Trabalhar com arquivos.
- Converter tipos.
- Acessar dados externos.
- Trabalhar com APIs.
- O erro for uma possibilidade esperada.

---

## Utilize LBYL quando:

- A verificação for simples.
- A condição evitar uma operação pesada.
- A validação fizer parte da regra do programa.

---

# Relação com Python

O Python segue bastante a filosofia EAFP.

Exemplo:

```python
try:
    arquivo = open("dados.txt")

except FileNotFoundError:
    print("Arquivo não encontrado")
```

Em vez de:

```python
if arquivo_existe:
    abrir_arquivo()
```

---

# Observações

- EAFP não significa ignorar erros.
- Exceções devem ser tratadas corretamente.
- Um código profissional sabe quando usar cada abordagem.

---

# Veja também

- [[Condições]]
- [[try-except-finally]]
- [[for]]
- [[for range]]
- [[while true]]
- [[while]]

