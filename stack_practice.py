# A railway reservation system maintains recently booked tickets using a stack. The latest booking is cancelled first.
class Stack:
    def __init__(self):
        self.tickets = []

        #q1 push a ticket id when ever a ticket is booked
    def push(self,ticket_id):
        self.tickets.append(ticket_id)
        print("Tickets booked successfully")

        #2.	Display all booked ticket IDs.

