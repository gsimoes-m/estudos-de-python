class ContaBancaria:
  """
  Cria uma conta bancária e permite realizar saques e depósitos.
  """
  def __init__(self,id,nome,saldo = 0):
    self.id = id
    self.nome = nome
    self.saldo = saldo
    print(f"Conta {self.id} criada com sucesso! Saldo atual: {self.saldo}")

  def __str__(self):
    return f"A conta {self.id} de {self.nome} tem {self.saldo:,.2f} reais"

  def deposito(self,valor):
    self.saldo += valor
    print(f"\nDepósito no valor de {valor:.2f} autorizado com sucesso para a conta {self.id}!")
    print(f"Saque atual: {self.saldo}")

  def sacar(self,valor):
    if valor > self.saldo:
      print(f"\nTransação NEGADA! Você não pode sacar mais do que o valor existente em sua conta! Saldo Atual: {self.saldo}")
    else:
      self.saldo -= valor
      print(f"\nSaque no valor de {valor:.2f} realizado com sucesso da conta {self.id}!")
      print(f"Saque atual: {self.saldo}")

c1 = ContaBancaria(153, "Gabriel", 1800)
print(c1)
print(c1.__doc__)
c1.deposito(1000)
c1.sacar(500123123)
