class Validator:

    @staticmethod
    def validate_vehicle(plate_number, vehicle_type):

        if plate_number < 0:
            print("Plate number must be greater than 0")
            return False
        elif vehicle_type not in ["Car", "Motorcycle", "Truck"]:
            print("Vehicle type must be one of Car, Motorcycle, Truck")
            return False
        return True

    @staticmethod
    def validate(show_parking_duration):
        if show_parking_duration < 0:
            print("Parking duration must be greater than 0")

    @staticmethod
    def validate(show_parking_duration):
        if show_parking_duration > 75
            print("Parking duration must be less than 75")