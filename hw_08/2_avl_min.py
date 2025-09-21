class Node:
    def __init__(self, key):
        self.val = key
        self.left = None
        self.right = None


def find_min(node):
    """Пошук найменшого значення в дереві"""
    if node is None:
        return None  # якщо дерево порожнє
    current = node
    while current.left is not None:
        current = current.left
    return current.val


# Приклад дерева:
#        20
#       /  \
#      8    22
#     / \
#    4   12

root = Node(20)
root.left = Node(8)
root.right = Node(22)
root.left.left = Node(4)
root.left.right = Node(12)

print("Найменше значення в дереві:", find_min(root))