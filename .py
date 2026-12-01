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
            self.left = self.insert(root.left,data)
        else:
            self.right = self.insert(root.right,data)
# Q2. Inorder function (ascending order)
    def inorder(self,root):
        if root is not None:
            self.inorder(root.left)
            print(root.data,end=" ")
            self.inorder(root.right)

# Reverse Inorder (descending order)
    def reverse(self,root):
        if root is not None:
            self.reverse(self.right)
            print(root.data,end=" ")
            self.reverse(root.left,end=" ")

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
        self.preorder(self.right)

# 3.	Find the highest and lowest scores
    def highest(self,root):
        if root is None:
            return None
        while root is not None:
            root = root.right

            return root.data

    def lowest(self,root):
        if root is None:
            return None
        while root is not None:
            root = root.left

            return root.data
    