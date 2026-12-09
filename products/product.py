from abc import ABC, abstractmethod
from .food_package import (FoodPackage,Wrapping,Bottle,Glass,Box)
# Definición los productos
class Product(ABC):
    def __init__(self,id:str,name:str,price:float):
      self.id = id
      self.name = name
      self.price = price     
    # Información del producto y su envase
    def describe(self):
        return f"Product - Type: {self.type()}, Name: {self.name}, Id: {self.id} , Price: {self.price} , {self.foodPackage().describe()}."   
    
    @abstractmethod
    def type(self) -> str:
        pass
    @abstractmethod
    def foodPackage(self)->FoodPackage:
        pass  
# Producto de tipo hamburguesa
class Hamburger(Product):
    def __init__(self,id:str,name:str,price:float):
        super().__init__(id,name,price)
    def type(self) -> str:
        return "Hamburguesa"
    def foodPackage(self) -> FoodPackage:
        return Wrapping()
# Producto de tipo soda        
class Soda(Product):
    def __init__(self, id: str, name: str, price: float):
        super().__init__(id, name, price)
    def type(self) -> str:
        return "Soda"
    def foodPackage(self) -> FoodPackage:
        return Glass()
# Producto de tipo bebida
class Drink(Product):
    def __init__(self, id: str, name: str, price: float):
        super().__init__(id, name, price)
    def type(self) -> str:
        return "Drink"
    def foodPackage(self) -> FoodPackage:
        return Bottle()
# Producto de tipo menú infantil
class HappyMeal(Product):
    def __init__(self, id: str, name: str, price: float):
        super().__init__(id, name, price)
    def type(self) -> str:
        return "HappyMeal"
    def foodPackage(self) -> FoodPackage:
        return Box()
