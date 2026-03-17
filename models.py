# models.py
from abc import ABC, abstractmethod

# Abstract Base Class
class StationAsset(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_revenue(self):
        pass


# FuelDispenser inherits StationAsset
class FuelDispenser(StationAsset):
    def __init__(self, name, liters_sold, price_per_liter):
        super().__init__(name)
        self.liters_sold = liters_sold
        self.price_per_liter = price_per_liter

    def calculate_revenue(self):
        revenue = self.liters_sold * self.price_per_liter
        return revenue


# CarWash inherits StationAsset
class CarWash(StationAsset):
    def __init__(self, name, cars_serviced, price_per_wash):
        super().__init__(name)
        self.cars_serviced = cars_serviced
        self.price_per_wash = price_per_wash

    def calculate_revenue(self):
        revenue = self.cars_serviced * self.price_per_wash
        return revenue# models.py
from abc import ABC, abstractmethod

# Abstract Base Class
class StationAsset(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_revenue(self):
        pass


# FuelDispenser inherits StationAsset
class FuelDispenser(StationAsset):
    def __init__(self, name, liters_sold, price_per_liter):
        super().__init__(name)
        self.liters_sold = liters_sold
        self.price_per_liter = price_per_liter

    def calculate_revenue(self):
        revenue = self.liters_sold * self.price_per_liter
        return revenue


# CarWash inherits StationAsset
class CarWash(StationAsset):
    def __init__(self, name, cars_serviced, price_per_wash):
        super().__init__(name)
        self.cars_serviced = cars_serviced
        self.price_per_wash = price_per_wash

    def calculate_revenue(self):
        revenue = self.cars_serviced * self.price_per_wash
        return revenue