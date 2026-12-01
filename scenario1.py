
# Binary Search Tree
# Online Examination Result Management

class Node:
    def __init__(self, score):
        self.data = score
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Q1. Insert a score
    def insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)
        else:
            root.right = self.insert(root.right, data)

        return root

    # Q2. Inorder function (ascending order)
    def inorder(self, root):
        if root is not None:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # Reverse Inorder (descending order)
    def reverse_inorder(self, root):
        if root is not None:
            self.reverse_inorder(root.right)
            print(root.data, end=" ")
            self.reverse_inorder(root.left)

    # Postorder function
    def postorder(self, root):
        if root is not None:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data, end=" ")

    # Preorder function
    def preorder(self, root):
        if root is not None:
            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    # Highest function
    def highest(self, root):
        if root is None:
            return None

        while root.right is not None:
            root = root.right

        return root.data

    # Lowest function
    def lowest(self, root):
        if root is None:
            return None

        while root.left is not None:
            root = root.left

        return root.data

    # Q4. Count students scoring above 50
    def count_score_50(self, root):
        if root is None:
            return 0

        count = 0

        if root.data > 50:
            count = 1

        return count + self.count_score_50(root.left) + self.count_score_50(root.right)

    # Q5. Search for a particular score
    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True

        if key < root.data:
            return self.search(root.left, key)
        else:
            return self.search(root.right, key)


# Main program
b = BST()

score = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]

for i in score:
    b.root = b.insert(b.root, i)

print("Original list:", score)

print("\nAscending order:")
b.inorder(b.root)

print("\nDescending order:")
b.reverse_inorder(b.root)

print("\nPreorder:")
b.preorder(b.root)

print("\nPostorder:")
b.postorder(b.root)

print("\nHighest Score:", b.highest(b.root))

print("Lowest Score:", b.lowest(b.root))

print("Score above 50:", b.count_score_50(b.root))

key = int(input("\nEnter score to search: "))

if b.search(b.root, key):
    print("Score found")
else:
    print("Score not found")
