# Declaração de Classes
class Lampada:
  def __init__(self, cor = "", modelo = "genérico"):
    self.cor = cor
    self.modelo = modelo

# Metodos de Instancia

  def acender(self):
    self.cor = "branco"
  def apagar(self):
    self.cor = "preto"
  def __str__(self):
    return f"Lâmpada de cor: {self.cor}, de modelo {self.modelo}" 

# Declaração de objeto

l1 = Lampada("azul","5V")

l2 = Lampada()
l2.acender()

l3 = Lampada("rosa","10V")
l3.apagar()

print(l1)
print(l2)
print(l3)
