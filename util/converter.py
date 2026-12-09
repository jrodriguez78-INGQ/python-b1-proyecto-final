from abc import ABC, abstractmethod
from users import Cashier, Customer
from products import Hamburger, Soda, Drink, HappyMeal


class Converter(ABC):
    @abstractmethod
    def convert(self, dataFrame, *args) -> list:
        pass

    def print(self, objects):
        for item in objects:
            print(item.describe())

# Convierto las tablas en objetos de tipo cajero
class CashierConverter(Converter):
    def convert(self, dataFrame):
        cashiers = []
        for _, row in dataFrame.iterrows():
            cashier = Cashier(str(row["dni"]),str(row["name"]),int(row["age"]),str(row["timetable"]),float(row["salary"]))
            cashiers.append(cashier)
        return cashiers
# Convierto las tablas en objetos de tipo cliente      
class CustomerConverter(Converter):
    def convert(self, dataFrame):
        customers = []
        for _, row in dataFrame.iterrows():
            customer = Customer(str(row["dni"]),str(row["name"]),int(row["age"]),str(row["email"]),str(row["postalcode"]))
            customers.append(customer)
        return customers
# Convierte las tablas en objetos de tipo producto
class ProductConverter(Converter):
    def convert(self, dataFrame, *args):
        if not args:
            raise ValueError("You must specify a product class")
        # Compruebo que se indique una clase de producto
        productClass = args[0]
        products = []

        for _, row in dataFrame.iterrows():
            product = productClass(str(row["id"]),str(row["name"]),float(row["price"]))
            products.append(product)

        return products

