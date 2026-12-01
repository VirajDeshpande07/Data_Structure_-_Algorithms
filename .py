# Binary Search Tree
# Online Examination Result Management
class Node:
    def __init__(self,score):
        self.data = score
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

# Q1. Insert a score
    def insert(self,root,data):
        if root is None:
            return Node(data)
        if data < root.data:
            root.left = self.insert(root.left,data)
        else:
            root.right = self.insert(root.right,data)
        return root
# Q2. Inorder function (ascending order)
    def inorder(self,root):
        if root is not None:
            self.inorder(root.left)
            print(root.data,end=" ")
            self.inorder(root.right)

# Reverse Inorder (descending order)
    def reverse(self,root):
        if root is not None:
            self.reverse(root.right)
            print(root.data,end=" ")
            self.reverse(root.left)

# Postorder function
    def postorder(self,root):
        if root is not None:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data,end=" ")

#preorder function
    def preorder(self,root):
        print(root.data,end=" ")
        self.preorder(root.left)
        self.preorder(root.right)

# 3.	Find the highest and lowest scores
    def highest(self,root):
        if root is None:
            return None
        while root.right is not None:
            root = root.right

        return root.data

    def lowest(self,root):
        if root is not None:
            return None
        while root.left is not None:
            root = root.left

        return root.data
    #4.	Count the number of students scoring above 50.
    def count_above_50(self,root):
        if root is None:
            return 0
        count = 0
        if root.data > 50:
            count = 1
        return count + self.count_above_50(root.left) + self.count_above_50(root.right)
    # Q5. Search for a particular score
    def search(self,root,key):
        if root is None:
            return False
        if root.data == key:
            return True
        if key < root.data:
            return self.search(root.left,key)
        else:
            return self.search(root.right,key)

#main program
b1 = BST()
score = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]
for i in score:
    b1.root = b1.insert(b1.root, i)

print("original list: ", score)

print("Display scores in ascending order: ")
b1.inorder(b1.root)

print("\n Descending order: ")
b1.reverse(b1.root)

print("\n find highest : ",b1.highest(b1.root))


print("\n lowest: ",b1.lowest(b1.root))


print("Student scoring above 50 : ")
b1.count_above_50(b1.root)

key = int(input("Enter key to search: "))
if b1.search(b1.root,key):
    print("key found")
else:
    print("not found")