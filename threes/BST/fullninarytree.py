class Node:
    def __init__ (self, data):
     self.data = data
     self. left = None
     self. right = None

def count_leaves(root):
   if root is None:
      return 0
   
   if root.left is None and root.right is None:
      return 1
   
   return count_leaves(root.left) + count_leaves(root.right)

root = Node("A")
root.left = Node("B")
root.right = Node("C")
root.left.left = Node("D")
root.left.right = Node("E")
root.right.right = Node("F")
root.right.right = Node("G")

print("leaf Node:", count_leaves(root))