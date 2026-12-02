# A railway reservation system maintains recently booked tickets using a stack. The latest booking is cancelled first.
class Stack:
    def __init__(self):
        self.tickets = []

        #q1 push a ticket id when ever a ticket is booked
    def push(self,ticket_id):
        self.tickets.append(ticket_id)
        print("Tickets booked successfully")

        #2.	Display all booked ticket IDs.
    def display(self):
        if len(self.tickets) == 0:
            print("No tickets booked")
        else:
            print("Booked ticket ids: ")
            for i in reversed(self.tickets):
                print(i)
        # 3. 3.	Cancel the most recently booked ticket.
    def cancel(self):
        if len(self.tickets) == 0:
            print("No tickets avaiable for cancellation")
        else:
            cancelled = self.tickets.pop()
            print("Cancelled ticket ids: ",cancelled)
            
