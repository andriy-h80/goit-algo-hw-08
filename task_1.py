
# Напишіть алгоритм (функцію), який знаходить найменше значення у двійковому дереві пошуку або в AVL-дереві.
# Візьміть будь-яку реалізацію дерева з конспекту чи з іншого джерела.

# Рішення:
# У двійковому дереві пошуку найменше значення завжди знаходиться у крайньому лівому вузлі.
# Алгоритм:
# Починаємо з кореня.
# Рухаємось уліво, доки є лівий нащадок.
# Коли дійшли до вузла без лівого нащадка — це і є мінімальне значення.


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1    # для AVL-дерев


def find_min(root):
    if root is None:
        return None
    current = root
    while current.left is not None:
        current = current.left
    return current.key


if __name__ == "__main__":

# --- Приклад ---
    root = Node(10)
    root.left = Node(8)
    root.right = Node(12)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right.left = Node(11)
    root.right.right = Node(15)

    print("Найменше значення в дереві:", find_min(root))
