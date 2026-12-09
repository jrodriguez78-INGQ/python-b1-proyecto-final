from abc import ABC, abstractmethod

class User(ABC):
   # Definición de las características comunes
  def __init__(self,dni:str,name:str,age:int):
    self.dni = dni
    self.name = name
    self.age = age    
   
  @abstractmethod
  def describe(self):
      pass
# Clase Cajero
class Cashier(User): 
  # Inicio con las características del cajero
  def __init__(self,dni:str,name:str,age:int,timeTable:str,salary:float):
      super().__init__(dni, name, age)
      self.timeTable = timeTable
      self.salary = salary      
  # Devuelvo la información del cajero
  def describe(self):
        return f"Cashier - Name: {self.name}, DNI: {self.dni} , Timetable: {self.timeTable}, Salary: {self.salary}."
# Clase Cliente
class Customer(User):
  # Inicio con las características del cliente
  def __init__(self,dni:str,name:str,age:int,email:str,postalCode:str):
      super().__init__(dni, name, age)
      self.email = email
      self.postalCode = postalCode
  # Devuelvo la información del cliente
  def describe(self):
        return f"Customer - Name: {self.name}, DNI: {self.dni} , Age: {self.age}, Email: {self.email}, Postal Code: {self.postalCode}"
