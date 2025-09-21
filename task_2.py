
# Напишіть алгоритм (функцію), який знаходить суму всіх значень у двійковому дереві пошуку або в AVL-дереві.
# Візьміть будь-яку реалізацію дерева з конспекту чи з іншого джерела.


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1    # для AVL-дерев


def sum_tree(root):
    if root is None:
        return 0
    return root.key + sum_tree(root.left) + sum_tree(root.right)


if __name__ == "__main__":

# --- Приклад ---
    root = Node(10)
    root.left = Node(8)
    root.right = Node(12)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right.left = Node(11)
    root.right.right = Node(15)

    print("Сума всіх значень у дереві:", sum_tree(root))
