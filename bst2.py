#hospital patient token management system
class Node:
    def __init__(self, token):
        self.data = token
        self.left = None
        self.right = None

class BST():
    def __init__(self):
        self.root = None

#insert tokens into BST

    def insert(self,root,data):
        if root is None:
            return Node(data)
        if data < root.data:
           root.left = self.insert(root.left,data)
        else:
            root.right = self.insert(root.right,data)

        return root
#search for token 40
    def search(self,root,key):
        if root is None:
            return False
        if root.data == key:
            return True
        if key < root.data:
            return self.search(root.left,key)
        else:
            return self.search(root.right,key)
#display all tokens in sorted order
    def inorder(self,root):
        if root is not None:
            self.inorder(root.left)
            print(root.data,end=" ")
            self.inorder(root.right)

# find the largest and smallest token number
    def largest(self,root):
        if root is None:
            return None
        while root.right is not None:
            root = root.right

        return root.data

    def smallest(self,root):
        if root is None:
            return None
        while root.left is not None:
            root = root.left
        return root.data

#main program 
t = BST()
token = [50,30,70,20,40,60,80,10]

for i in token:
    t.root = t.insert(t.root,i)
# original token list 
print("original tokens")
print(token)
#search for token 40
key = int(input("ENTER KEY TO SEARCH: "))
if t.search(t.root,key):
    print("Key found")
else:
    print("not found")

#display all token in sorted order
print("Tokens in sorted order: ")
t.inorder(t.root)


# find the smallest and largest
print("\n largest token: ",t.largest(t.root))


print("\n smallest token: ",t.smallest(t.root))



    


