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

        #4. Search for particular ticket id
    def search(self,ticket_id):
        if ticket_id in self.tickets:
            print("Ticket id found")
        else:
            print("Ticket id not found")

        #5. Display the total no of tickets booked
    def count(self):
        print("Total number of tickets booked: ",len(self.tickets))
# Main program
s = Stack()

while True:
    print("\n--- Railway Reservation System ---")
    print("1. Book Ticket")
    print("2. Display Tickets")
    print("3. Cancel Ticket")
    print("4. Search Ticket")
    print("5. Count Tickets")
    print("6. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        ticket_id = int(input("Enter Ticket ID: "))
        s.push(ticket_id)

    elif ch == 2:
        s.display()

    elif ch == 3:
        s.cancel()

    elif ch == 4:
        ticket_id = int(input("Enter Ticket ID to search: "))
        s.search(ticket_id)

    elif ch == 5:
        s.count()

    elif ch == 6:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
