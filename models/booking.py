class Booking:
    def __init__(self, booking_id, schedule_id, customer_name, number_of_tickets, booking_date, ticket_price):
        self.booking_id = booking_id
        self.schedule_id = schedule_id
        self.customer_name = customer_name
        self.number_of_tickets = int(number_of_tickets)
        self.booking_date = booking_date
        self.ticket_price = float(ticket_price)

    def __str__(self):
        return f"{self.booking_id}|{self.schedule_id}|{self.customer_name}|{self.number_of_tickets}|{self.booking_date}|{self.ticket_price}"