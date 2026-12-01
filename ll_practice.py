#A supermarket maintains product information using a singly linked list. Each node contains Product ID, Product Name, Quantity, and Price.
class Node:
    def __init__(self,P_id,Pname,Qnty,Price):
        self.P_id = P_id
        self.Pname = Pname
        self.Qnty = Qnty
        self.Price = Price

class LinkedList():
    def __init__(self):
        self.head = None

# add a new product

    def append(self, P_id, Pname, Qnty, Price):
        new = Node(P_id, Pname, Qnty, Price)

        if self.head is None:
            self.head = new
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = new
        print('Product added successfully!')

# 2.	Search for a product using Product ID.
    def search(self,P_id):
        temp = self.head

        while temp is not None:
            if temp.P_id == P_id:
                print("Product Found")
                print("Product Id: ",temp.P_id)
                print("Product Name: ",temp.Pname)
                return 
            temp = temp.next

        print("Product Not found")
# update product quantity
    def update(self,P_id,Qnty):
        temp = self.head

        while temp is not None:
            temp.P_id == P_id
            temp.Qnty = Qnty
            print("Quantity updated !")
        temp = temp.next
    print("Product not found")

#5.	Display all products
    def display(self):
        if self.head is None:
            print("List is empty")
            return 

        temp = self.head
        while temp is not None:
            print("\n===Product Details===")
            print("Product Id: ",temp.P_id)
            print("Product Name: ",temp.Pname)
            print("Product Price: ",temp.Price)
            print("Product Quantity: ", temp.Qnty)
# find product with highest price
    def higehst_price(self):
        if self.head is None:
            print("list is empty")
            return
        temp = self.head
        highest = self.head

        while temp is not None:
            if temp.Price > highest.Price:
                highest = temp
            temp = temp.next
        print("Highest Price Product: ",highest.Pname)

#main program 
l = LinkedList()

while True:
    print("\n ========Supermarket Management System========")
    print("1. Add PRoduct")
    print("2. Search for the product")
    print("3. Update Product Quantity")
    print("4.Display all the products")
    print("5.Display product with highest value")
    print("6.Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        pid = int(input("Enter product id: "))
        pname = input("Enter product name: ")
        price = float(input("Enter product Price: "))
        qnty = int(input("Enter product quantity: "))

    elif ch == 2:
        P_id = int(input("enter pid to search: "))
        l.search(P_id)

    elif ch == 3:
        P_id = int(input("Enter product id: "))
        Qnty = int(input("Enter new Quantity: "))
        l.update(P_id,qnty)

    elif ch == 4:
        l.display()

    elif ch == 5:
        l.higehst_price()
        break
    elif ch == 6:
        print("Exiting Program ...")
        break
    else:
        print("Invalid Choice")




