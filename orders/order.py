from users import *
from products import *

class Order:
  # Inicio del pedido con un cajero y un cliente
  def __init__(self, cashier:Cashier, customer:Customer):
    self.cashier = cashier
    self.customer = customer
    self.products = []
  # Añado un producto al pedido
  def add(self, product : Product):
      self.products.append(product)
# Calculo el precio total de los productos
  def calculateTotal(self) -> float:
      total = 0.0
      for product in self.products:
          total += product.price
      return total
  # Muestro el resumen completo del pedido
  def show(self):    
    print("Hello : "+self.customer.describe())
    print("Was attended by : "+self.cashier.describe())
    for product in self.products:
      print(product.describe())
    print(f"Total price : {self.calculateTotal()}")
