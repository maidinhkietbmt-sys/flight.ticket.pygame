class FlightSchedule:
    def __init__(self, schedule_id, flight_id, departure_date, departure_time, ticket_price, available_seats):
        self.schedule_id = schedule_id
        self.flight_id = flight_id
        self.departure_date = departure_date
        self.departure_time = departure_time
        self.ticket_price = float(ticket_price)
        self.available_seats = int(available_seats)

    def __str__(self):
        return f"{self.schedule_id}|{self.flight_id}|{self.departure_date}|{self.departure_time}|{self.ticket_price}|{self.available_seats}"