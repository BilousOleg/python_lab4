from logger import log_operation

class Node:
  def __init__(self, key, value, left=None, right=None):
    self.key = key
    self.value = value
    self.left = left
    self.right = right

class BSTree:
  def __init__(self):
    self.root = None

  def __insert(self, node, key, value):
    if node is None:
      return Node(key, value)

    if key == node.key:
      node.value = value
    elif key < node.key:
      node.left = self.__insert(node.left, key, value)
    else:
      node.right = self.__insert(node.right, key, value)

    return node

  def __search(self, node, key):
    if node is None:
      return None

    if key == node.key:
      return node
    elif key < node.key:
      return self.__search(node.left, key)
    else:
      return self.__search(node.right, key)

  def __find_min(self, node):
    if node.left is None:
      return (node.key, node.value)

    return self.__find_min(node.left)

  def __find_max(self, node):
    if node.right is None:
      return (node.key, node.value)

    return self.__find_max(node.right)

  def __inorder_traversal(self, node):
    if node is None:
      return

    for item in self.__inorder_traversal(node.left):
      yield item

    yield (node.key, node.value)

    for item in self.__inorder_traversal(node.right):
      yield item

  def __get_height(self, node):
    if node is None:
      return 0

    left_height = self.__get_height(node.left)
    right_height = self.__get_height(node.right)

    return 1 + max(left_height, right_height)

  def __find_range(self, node, min_key, max_key, result):
    if node is None:
      return

    if min_key < node.key:
      self.__find_range(node.left, min_key, max_key, result)

    if min_key <= node.key <= max_key:
      result.append((node.key, node.value))

    if node.key < max_key:
      self.__find_range(node.right, min_key, max_key, result)

  def __delete(self, node, key):
    if node is None:
      return None

    if key < node.key:
        node.left = self.__delete(node.left, key)
    elif key > node.key:
        node.right = self.__delete(node.right, key)
    else:
      if node.left is None:
        return node.right

      if node.right is None:
        return node.left

      successor_key, successor_value = self.__find_min(node.right)

      node.key = successor_key
      node.value = successor_value

      node.right = self.__delete(node.right, successor_key)

    return node

  def __is_valid_bst(self, node, min_key, max_key):
    if node is None:
      return True

    if min_key is not None and node.key <= min_key:
      return False

    if max_key is not None and node.key >= max_key:
      return False

    return (
      self.__is_valid_bst(node.left, min_key, node.key)
      and self.__is_valid_bst(node.right, node.key, max_key)
    )

  def insert(self, key, value):
    self.root = self.__insert(self.root, key, value)
    log_operation(key)

  def search(self, key):
    result = self.__search(self.root, key)

    if result is None:
      raise KeyError("Nothing found")

    return result.value

  def find_min(self):
    if self.root is None:
      raise KeyError("Tree is empty")

    return self.__find_min(self.root)

  def find_max(self):
    if self.root is None:
      raise KeyError("Tree is empty")

    return self.__find_max(self.root)

  def inorder_traversal(self):
    yield from self.__inorder_traversal(self.root)

  def get_height(self, key=None):
    if key is None:
      return self.__get_height(self.root)

    node = self.__search(self.root, key)

    if node is None:
      raise KeyError(key)

    return self.__get_height(node)

  def find_range(self, min_key, max_key):
    if min_key > max_key:
      raise ValueError("min_key cannot be greater than max_key")

    result = []
    self.__find_range(self.root, min_key, max_key, result)

    return result

  def delete(self, key):
    if self.__search(self.root, key) is None:
      raise KeyError(key)

    self.root = self.__delete(self.root, key)

  def is_valid_bst(self):
    return self.__is_valid_bst(self.root, None, None)