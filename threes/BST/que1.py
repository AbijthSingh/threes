class Node:
    def __init__ (self, data):
     self.data = data
     self. left = None
     self. right = None

def postorder(root):
   if root:
      postorder(root.left)
      postorder(root.right)
      print(root.data, end= " ")

root3 = Node(8)
root3.left = Node(3)
root3.right = Node(10)
root3.left.left = Node(1)
root3.left.right = Node(6)
root3.right.right = Node(14)

print("postorder traversal (numbers):")
postorder(root3)
print("\n")