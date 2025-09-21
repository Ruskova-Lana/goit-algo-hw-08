class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


# Додаємо нові значення у дерево (BST)
def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root


# Функція для знаходження суми всіх значень
def sum_tree(root):
    if root is None:
        return 0
    return root.val + sum_tree(root.left) + sum_tree(root.right)


# Тест
if __name__ == "__main__":
    root = Node(10)
    root = insert(root, 5)
    root = insert(root, 15)
    root = insert(root, 3)
    root = insert(root, 7)
    root = insert(root, 12)
    root = insert(root, 18)

    print("Сума всіх значень у дереві:", sum_tree(root))
