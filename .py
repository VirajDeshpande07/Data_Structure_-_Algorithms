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
