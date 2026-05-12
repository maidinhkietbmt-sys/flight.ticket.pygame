from models.booking import Booking
from datetime import date

class FlightManager:
    def __init__(self):
        self.flights = []
        self.schedules = []
        self.bookings = []

    def add_flight(self, flight):
        self.flights.append(flight)

    def add_schedule(self, schedule):
        self.schedules.append(schedule)

    def create_booking(self, booking_id, schedule_id, customer_name, number_of_tickets):
        for schedule in self.schedules:
            if schedule.schedule_id == schedule_id:
                if schedule.available_seats >= number_of_tickets:
                    schedule.available_seats -= number_of_tickets

                    booking = Booking(
                        booking_id,
                        schedule_id,
                        customer_name,
                        number_of_tickets,
                        str(date.today()),
                        schedule.ticket_price
                    )

                    self.bookings.append(booking)
                    return True

        return False

    def save_data(self):
        with open("data/flights.txt", "w", encoding="utf-8") as f:
            for flight in self.flights:
                f.write(str(flight) + "\n")

        with open("data/schedules.txt", "w", encoding="utf-8") as f:
            for schedule in self.schedules:
                f.write(str(schedule) + "\n")

        with open("data/bookings.txt", "w", encoding="utf-8") as f:
            for booking in self.bookings:
                f.write(str(booking) + "\n")