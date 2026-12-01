# CS3 Pair Assessment: Fare System
# Authors: Eriona Gwen D. Basio, Datu Zee shan A. Aliman
# Section: Potassium

from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract base class for every public vehicle."""

    def __init__(self, plate_number, capacity):
        self._plate_number = plate_number
        self._capacity = capacity

    def get_plate_number(self):
        return self._plate_number

    def set_plate_number(self, plate_number):
        self._plate_number = plate_number

    def get_capacity(self):
        return self._capacity

    def set_capacity(self, capacity):
        if isinstance(capacity, int) and not isinstance(capacity, bool) and capacity > 0:
            self._capacity = capacity
        else:
            print("Invalid capacity.")
            
    @abstractmethod
    def compute_fare(self, distance_km):
        pass

    @abstractmethod
    def describe(self):
        pass


# ===== Jeepney class (Developer A) =====
class Jeepney(Vehicle):
    def __init__(self, plate_number, capacity, route):
        super().__init__(plate_number, capacity)
        self._route = route

    def get_route(self):
        return self._route

    def set_route(self, route):
        self._route = route

    def compute_fare(self, distance_km):
        if distance_km <= 4:
            fare = 13.00
        else:
            fare = 13.00 + (distance_km - 4) * 1.80
        return round(fare, 2)

    def describe(self):
        return f"Jeepney {self._plate_number} | Route: {self._route} | Seats: {self._capacity}"

# ===== Tricycle class (Developer B) =====
class Tricycle(Vehicle):
    def __init__(self, plate_number, capacity, barangay):
        super().__init__(plate_number, capacity)
        self._barangay = barangay

    def get_barangay(self):
        return self._barangay

    def set_barangay(self, barangay):
        self._barangay = barangay

    def compute_fare(self, distance_km):
        if distance_km <= 2:
            fare = 20.00
        else:
            fare = 20.00 + (distance_km - 2) * 5.00
        return round(fare, 2)

    def describe(self):
        return f"Tricycle {self._plate_number} | Barangay: {self._barangay} | Seats: {self._capacity}"

# ===== Test code (Part 6 only) =====