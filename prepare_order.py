"""
Ejercicio 1: Sistema de comida rápida
 
Implementar un paquete llamado ‘products' que tiene dos módulos: ‘food_package.py' y ‘product.py', con la siguiente estructura:

products/
        __init__.py
        food_package.py
        product.py

El módulo food_package.py contendrá una clase abstracta denominada 'FoodPackage' con dos funciones abstractas: 'def pack(self)  -> str ' y 'def material(self) -> str '. Esta clase nos permite crear un tipo específico de paquete o envoltura dependiendo del tipo de alimento a empacar, por ejemplo:

Un vaso de soda puede ser empacado en un paquete tipo vaso y el material puede ser cartón. 
Una hamburguesa puede ser empacada en un paquete tipo envoltura de papel y el material puede ser aluminio.

En el mismo módulo se deberán incluir las implementaciones concretas para cada una de las siguientes clases ‘Wrapping’, ‘Bottle’, ‘Glass’ y ‘Box’, es decir, estas deben implementar los métodos anteriores y devolver un valor. Por ejemplo, la clase ‘Wrapping’ se puede definir como:

class Wrapping(FoodPackage):  
  def pack(self):
    return "Food Wrap Paper"
  def material(self):
    return "Aluminium" 

El módulo 'product.py’ contendrá una clase abstracta denominada 'Product' con dos funciones abstractas: 'def type(self) -> str' y 'def foodPackage(self)-> FoodPackage. Esta clase nos permita crear un producto específico y relacionarlo con su tipo de empaque por ejemplo:

Un producto con código de barras G1, es una soda Sprite cuyo precio es de 5 euros, pertenece al tipo Soda y puede ser empacado en un paquete tipo vaso y el material puede ser cartón. 
Un producto con código de barras H1, es una hamburguesa Bacon  cuyo precio es de 15 euros, pertenece al tipo Hamburger y puede ser empacado en un paquete un paquete tipo envoltura de papel y el material puede ser aluminio.

En el mismo módulo se deberán incluir las implementaciones concretas para cada una de las clases ‘Hamburger’, ‘Soda’, ‘Drink’ y ‘HappyMeal’, es decir, de forma parecida al módulo anterior, estas deben implementar los métodos anteriores y devolver un valor. Por ejemplo, la clase ‘Hamburger’, se puede definir como:

class Hamburger(Product):
    def __init__(self, id:str, name:str, price:float):
        super().__init__(id,name,price)
    def type(self) -> str:
        return "Hamburger"
    def foodPackage(self) -> FoodPackage:
        return Wrapping()
        
Implementar un paquete llamado ‘users' que tiene un módulo ‘user.py', con la siguiente estructura:

users/
        __init__.py
        user.py

El módulo 'user.py' contendrá una clase abstracta denominada ‘User’ que tiene un constructor por defecto para los siguientes datos 'def __init__(self, dni:str, name:str, age:int) ', con una función abstracta: 'def describe(self) '.

Luego en el mismo módulo se deberán incluir las implementaciones concretas para cada una de las clases ‘Cashier’ y ‘Customer’, es decir, estas deben implementar los métodos anteriores y devolver un valor. Adicionalmente, estas clases se diferencian por los parámetros que reciben sus constructores, por tanto, debemos hacer uso de herencia para inicializar el constructor de la clase padre y agregar características propias a cada clase.  

Implementar un paquete llamado 'util' que tiene dos módulos, denominados 'file_manager.py' y 'converter.py’, con la siguiente estructura:

util/
        __init__.py
        file_manager.py
        converter.py

El módulo ‘file_manager.py' contendrá una clase ‘CSVFileManager’ la cual es una implementaciòn libre y debe incluir las funciones:

La función 'def read(self)' lee un archivo en formato CSV y permite exportar su resultado como un Data Frame.
La función 'def write(self, dataFrame)' convierte un Data Frame en un archivo CSV. Esta es una función opcional, se deja al estudiante la implementación.

Los archivos en formato CSV se encuentran en la ruta “data/”, a continuación, se describe el contenido de cada archivo:

cashiers.csv: Información de los cajeros que harán uso del sistema.
customers.csv: Información de los clientes que harán uso del sistema.
drinks.csv: Información de los diferentes tipos de bebidas.
sodas.csv: Información de los diferentes tipos de gaseosas.
hamburgers.csv: Información de los diferentes tipos de hamburguesas.
happyMeal.csv: Información de los diferentes tipos de happy meals.

El módulo 'converter.py' contendrá una clase denominada ‘Converter’ con una función abstracta para convertir las filas de un Data Frame en instancias de objetos. La función sería ‘def convert(self, dataFrame, *args) -> list’. Adicionalmente esta clase debe incluir un método que permite imprimir la información de los objetos ‘def print(self, list)’. En el mismo módulo se deberán incluir las implementaciones específicas que permitan leer los archivos en formato CSV y convertir sus filas en objetos de cada clase utilizando los paquetes product y users.

Implementar un paquete llamado 'orders' que tiene un módulo 'order.py', con la siguiente estructura:

orders/
        __init__.py
        order.py

El módulo 'order.py' contendrá una clase denominada ‘Order’ con un constructor ‘def __init__(self, cashier:Cashier, customer:Customer):’, el cual permite inicializar la clase con los datos del cajero, del cliente y la lista de productos vacía por defecto. Además, debe incluir tres funciones para agregar productos, calcular el total de la orden solicitada y mostrar la información de la orden que está siendo procesada. Las funciones son ‘def add(self, product: Product)', ' def calculateTotal(self) -> float' y ‘def show(self)’, respectivamente.

Finalmente tendremos una clase principal que se llamará ‘PrepareOrder’ en la cual se deberá realizar una implementación que permita integrar los diferentes módulos empleados para leer los archivos en formato CSV y convertirlos en objetos. La implementación de esta clase es libre, es decir, no indicaremos las funciones que debe contener, pero la funcionalidad de la clase debe permitir crear una opción de menú que permita buscar los clientes, los cajeros y los productos para finalmente crear una orden. 

Se sugiere utilizar los métodos de entrada de teclado para leer los datos del dni cajero, cliente e id de los productos. 


A grandes rasgos, la aplicación seguiría los siguientes pasos:

1)	Leer archivos en formato csv: 
a.	Leer cada archivo en formato csv: Utilizar una instancia de la clase 'CSVFileManager' y llamar al método 'read()'.
2)	Convertir a listas de objetos:
a.	Convertir cajeros: Función creada por el alumno  
b.	Convertir clientes: Función creada por el alumno 
c.	Convertir productos: Función creada por el alumno 
3)	Preparar Orden:
a.	Buscar cajero por dni: Función creada por el alumno y debe devolver una instancia de tipo cajero.
b.	Buscar cliente por dni. Función creada por el alumno y debe devolver una instancia de tipo cliente.
c.	Inicializar Orden: Utilizar una instancia la clase 'Order', e inicializar con su constructor por defecto.
d.	Mostrar productos a vender: Función creada por el alumno.
e.	Escoger productos: Función creada por el alumno.
f.	Agregar productos: Utilizar la instancia la clase 'Order', del paso c y llamar al método 'add()'.
4)	Mostrar Orden: Utilizar la instancia la clase 'Order', del paso c y llamar al método 'show()'


"""
from pathlib import Path
from users import Cashier, Customer
from products import Hamburger, Soda, Drink, HappyMeal
from orders import Order
from util.file_manager import CSVFileManager
from util.converter import (CashierConverter,CustomerConverter,ProductConverter)

# Clase principal para gestionar los pedidos    
class PrepareOrder:
    def __init__(self):

        self.data_path = Path(__file__).resolve().parent / "data"

        # Creo conversores
        self.cashierConverter = CashierConverter()
        self.customerConverter = CustomerConverter()
        self.productConverter = ProductConverter()

        # Leo los archivos CSV
        self.cashiersData = CSVFileManager(self.data_path / "cashiers.csv").read()
        self.customersData = CSVFileManager(self.data_path / "customers.csv").read()
        self.drinksData = CSVFileManager(self.data_path / "drinks.csv").read()
        self.sodasData = CSVFileManager(self.data_path / "sodas.csv").read()
        self.hamburgersData = CSVFileManager(self.data_path / "hamburgers.csv").read()
        self.happyMealsData = CSVFileManager(self.data_path / "happyMeal.csv").read()

        # Convierto los CSV en objetos
        self.cashiers = self.cashierConverter.convert(self.cashiersData)     
        self.customers = self.customerConverter.convert(self.customersData)
        self.drinks = self.productConverter.convert(self.drinksData, Drink)
        self.sodas = self.productConverter.convert(self.sodasData, Soda)
        self.hamburgers = self.productConverter.convert(self.hamburgersData, Hamburger)
        self.happyMeals = self.productConverter.convert(self.happyMealsData, HappyMeal)

        # Reuno los productos en una lista
        self.products = (self.drinks + self.sodas + self.hamburgers + self.happyMeals)

    # Busco al cajero por DNI
    def findCashier(self, dni: str):
        for cashier in self.cashiers:
            if cashier.dni == str(dni):
                return cashier
        return None

    # Busco al cliente por DNI
    def findCustomer(self, dni: str):
        for customer in self.customers:
            if customer.dni == str(dni):
                return customer
        return None

    # Muestro cajeros
    def showCashiers(self):
        print("\n--- AVAILABLE CASHIERS ---")
        self.cashierConverter.print(self.cashiers)

    # Muestro clientes
    def showCustomers(self):
        print("\n--- AVAILABLE CUSTOMERS ---")
        self.customerConverter.print(self.customers)

    # Muestro productos
    def showProducts(self):
        print("\n--- AVAILABLE PRODUCTS ---")
        self.productConverter.print(self.products)

    # Creación de un nuevo pedido
    def prepareOrder(self):
        print("\n========== NEW ORDER ==========")
        # Buscar cajero
        self.showCashiers()
        while True:
            dniCashier = input("\nEnter cashier DNI: ").strip()
            cashier = self.findCashier(dniCashier)
            if cashier is not None:
                break
            print("Cashier not found. Try again.")

        # Busco al cliente
        self.showCustomers()
        while True:
            dniCustomer = input("\nEnter customer DNI: ").strip()
            customer = self.findCustomer(dniCustomer)
            if customer is not None:
                break
            print("Customer not found. Try again.")

        # Gestión del pedido
        order = Order(cashier, customer)

        # Muestro la carta
        self.showProducts()
        print("\nEnter product ID to add a product.")
        print("Type FINISH to complete the order.")

        # Selección de los productos
        while True:
            productId = input("\nProduct ID: ").strip()
            if productId.upper() == "FINISH":
                break
            selectedProduct = None
            for product in self.products:
                if product.id == productId:
                    selectedProduct = product
                    break
            if selectedProduct is None:
                print("Product not found. Try again.")
            else:
                order.add(selectedProduct)
                print(f"{selectedProduct.name} added successfully.")

        # Muestro el pedido
        if not order.products:
            print("\nNo products were selected.")
        else:
            print("\n========== ORDER SUMMARY ==========")
            order.show()

    # Menú principal
    def run(self):
        while True:
            print("\n========== FAST FOOD SYSTEM ==========")
            print("1. Show cashiers")
            print("2. Show customers")
            print("3. Show products")
            print("4. Prepare a new order")
            print("5. Exit")
            option = input("\nSelect an option: ").strip()

            if option == "1":
                self.showCashiers()
            elif option == "2":
                self.showCustomers()
            elif option == "3":
                self.showProducts()
            elif option == "4":
                self.prepareOrder()
            elif option == "5":
                print("\nThank you for using the system!")
                break
            else:
                print("\nInvalid option. Select between 1 and 5.")

if __name__ == "__main__":
    application = PrepareOrder()
    application.run()


