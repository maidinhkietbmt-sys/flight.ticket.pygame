class Flight:
    def __init__(self, flight_id, airline, origin, destination, duration):
        self.flight_id = flight_id
        self.airline = airline
        self.origin = origin
        self.destination = destination
        self.duration = duration

    def __str__(self):
        return f"{self.flight_id}|{self.airline}|{self.origin}|{self.destination}|{self.duration}"