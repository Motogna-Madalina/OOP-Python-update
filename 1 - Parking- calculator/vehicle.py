import datetime


class Vehicle:

    _id_counter = 1

    def __init__(self, plate_number, vehicle_type):

        self.id = Vehicle._id_counter
        Vehicle._id_counter += 1

        self.plate_number = plate_number
        self.vehicle_type = vehicle_type



    def get_id(self):
        return self.id

    def get_plate_number(self):
        return self.plate_number

    def get_vehicle_type(self):
        return self.vehicle_type

    def set_id(self, id):
        self.id = id

    def set_plate_number(self, plate_number):
        self.plate_number = plate_number

    def set_vehicle_type(self, vehicle_type):
        self.vehicle_type = vehicle_type

    #if the vehicle_type ist motorcycle, the price is 0.7, if it is a truck, the price is 1.0, if it is a transporter, the price is 1.5









