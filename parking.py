"""Lecture 14 - Parking Fee Calculator
Muhammad Basil Shahid | fbt250065
"""
from abc import ABC, abstractmethod


class ParkingRate(ABC):
    @abstractmethod
    def calculate(self, hours: int) -> int:
        """Return the fee in SAR for a valid parking duration."""


class HourlyRate(ParkingRate):
    def calculate(self, hours):
        return hours * 5


class DailyRate(ParkingRate):
    def calculate(self, hours):
        return 40  


class WeekendRate(ParkingRate):
    def calculate(self, hours):
        return hours * 3


class ParkingSystem:
    def __init__(self, strategy: ParkingRate):
        self._strategy = strategy

    def setStrategy(self, strategy: ParkingRate):
        self._strategy = strategy

    def calculateFee(self, hours: int) -> int:
        if type(hours) is not int or not 1 <= hours <= 24:
            raise ValueError("Enter a whole number from 1 to 24.")
        return self._strategy.calculate(hours)


def main():
    parking = ParkingSystem(HourlyRate())
    while True:
        print("\nParking Fee Calculator")
        print("1. Hourly  - SAR 5 per hour")
        print("2. Daily   - SAR 40 for up to 24 hours")
        print("3. Weekend - SAR 3 per hour")
        print("0. Exit")
        choice = input("Choose a rate: ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            parking.setStrategy(HourlyRate())
        elif choice == "2":
            parking.setStrategy(DailyRate())
        elif choice == "3":
            parking.setStrategy(WeekendRate())
        else:
            print("Choose 0, 1, 2 or 3.")
            continue

        while True:
            try:
                hours = int(input("Parking hours (1-24): "))
                fee = parking.calculateFee(hours)
                print(f"Parking fee: SAR {fee}")
                break
            except ValueError:
                print("Enter a whole number from 1 to 24.")


if __name__ == "__main__":
    main()
