
from vehicle import Vehicle
from validator import Validator




#-------------------------------------------------------------------------
class ParkingManager:

    def __init__(self):

        self.vehicle = None

    def add_vehicle(self):
        plate_number = int(input("Plate Number: "))
        vehicle_type = str(input("Vehicle Type (Motorcycle/Truck/Transporter): "))

        if Validator.validate_vehicle(
                plate_number,
                vehicle_type
        ):
            self.vehicle = Vehicle(
                plate_number,
                vehicle_type
            )
            print("Vehicle saved.")

    class Tariff:

        def __init__(self, name, base_price, price_per_kg):
            self.name = name
            self.base_price = base_price
            self.price_per_kg = price_per_kg
    def show_tariffs(self):

        print("\nAvailable Tariffs")

        print("1. Standard")
        print("2. Short term parking")
        print("3. Long-term parking")

        choice = int(input("Choose tariff: "))

        if choice == 1:
            tariff = 1

        elif choice == 2:
            tariff = 2

        elif choice == 3:
            tariff = 3

        else:
            print("Invalid tariff.")
            return


        print(
            "Passt"
        )



            # we have to calculate the hours of the parking

    def show_parking_duration(self, start_time, end_time):
        start_time_str = input("Enter start time (YYYY-MM-DD HH:MM): ")
        end_time_str = input("Enter end time (YYYY-MM-DD HH:MM): ")

        start_time = datetime.datetime.strptime(start_time_str, "%Y-%m-%d %H:%M")
        end_time = datetime.datetime.strptime(end_time_str, "%Y-%m-%d %H:%M")

        duration = end_time - start_time
        days = duration.days
        hours = duration.seconds // 3600
        print(f"Parking duration: {days} days and {hours} hours")

        return days, hours

    def calculate_price(self):

        if self.vehicle is None:
            print("No vehicle.")
            return

        self.show_tariffs()

        choice = int(input("Choose tariff: "))

        if choice == 1:
            tariff = self.tariffs[0]

        elif choice == 2:
            tariff = self.tariffs[1]

        elif choice == 3:
            tariff = self.tariffs[2]

        else:
            print("Invalid tariff.")
            return


        price = (
                'calculate price'
        )

        print(
            f"Ticket Price: {price:.2f} €"
        )

    def show_label(self):

        if self.vehicle is None:
            print("No vehicle.")
            return

        print("\n----- PARKING -----")

        print()
