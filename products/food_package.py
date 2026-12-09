from abc import ABC, abstractmethod

class FoodPackage (ABC): 
    @abstractmethod
    def pack(self)  -> str:
        pass
    @abstractmethod
    def material(self) -> str:
        pass
    # Muestra la información del envase
    def describe(self):
        return f"Empaque: {self.pack()} , Material: {self.material()}"    
# Envoltura para hamburguesas    
class Wrapping(FoodPackage):  
    def pack(self):
        return "Food Wrap Paper"
    def material(self):
        return "Aluminium"
# Envase en botella
class Bottle(FoodPackage):  
    def pack(self):
        return "Bottle"
    def material(self):
        return "Plastic"
# Envase en vaso      
class Glass(FoodPackage):  
    def pack(self):
        return "Glass"
    def material(self):
        return "Cardboard"
# Envase en caja
class Box(FoodPackage):  
    def pack(self):
        return "Box"
    def material(self):
        return "Cardboard"
