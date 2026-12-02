import json
from logger import log_operation

class Deleted:
  def __reduce__(self):
    return get_deleted, ()

def get_deleted():
  return _DELETED

_DELETED = Deleted()

class MyHashTable:
  def __init__(self, capacity=11):
    self.capacity = capacity
    self.table = [None] * capacity
    self.size = 0

  def index(self, i, key):
    return (self.hash1(key) + i * self.hash2(key)) % self.capacity

  def hash1(self, key):
    return hash(key) % self.capacity

  def hash2(self, key):
    return 1 + (hash(key) % (self.capacity - 1))

  @staticmethod
  def is_prime(n):
    if n < 2:
      return False

    i = 2

    while i * i <= n:
      if n % i == 0:
        return False
      i += 1

    return True

  def next_prime(self, n):
    while not self.is_prime(n):
      n += 1

    return n

  def _insert(self, key, value):
    i = 0
    deleted_index = None

    while i < self.capacity:
      index = self.index(i, key)
      current = self.table[index]

      if current is _DELETED:
        if deleted_index is None:
          deleted_index = index

      elif current is None:
        target_index = deleted_index if deleted_index is not None else index
        self.table[target_index] = (key, value)
        self.size += 1
        return True

      elif current[0] == key:
        self.table[index] = (key, value)
        return False

      i += 1

    if deleted_index is not None:
      self.table[deleted_index] = (key, value)
      self.size += 1
      return True

    raise Exception("Hash table is full")

  def rehash(self):
    old_table = self.table

    self.capacity = self.next_prime(self.capacity * 2)
    self.table = [None] * self.capacity
    self.size = 0

    for item in old_table:
      if item is not None and item is not _DELETED:
        key, value = item
        self._insert(key, value)

  def put(self, key, value):
    is_new = self._insert(key, value)

    if is_new and self.size / self.capacity > 0.7:
      self.rehash()
    
    log_operation(key)

  def get(self, key):
    i = 0

    while i < self.capacity:
      index = self.index(i, key)
      current = self.table[index]

      if current is None:
        raise KeyError(key)

      if current is _DELETED:
        i += 1
        continue

      if current[0] == key:
        return current[1]

      i += 1

    raise KeyError(key)
  
  def remove(self, key):
    i = 0

    while i < self.capacity:
      index = self.index(i, key)
      current = self.table[index]

      if current is None:
        raise KeyError(key)

      if current is _DELETED:
        i += 1
        continue

      if current[0] == key:
        self.table[index] = _DELETED
        self.size -= 1
        return

      i += 1

    raise KeyError(key)
  
  def __len__(self):
    return self.size
  
  def __setitem__(self, key, value):
    self.put(key, value)

  def __getitem__(self, key):
    return self.get(key)

  def __iter__(self):
    for item in self.table:
      if item is not None and item is not _DELETED:
        yield item[0]

  def items(self):
    for item in self.table:
      if item is not None and item is not _DELETED:
        yield item

  def save_to_json(self, filename):
    data = [
      {"key": key, "value": value}
      for key, value in self.items()
    ]

    with open(filename, "w", encoding="utf-8") as file:
      json.dump(data, file, ensure_ascii=False, indent=4)

  @classmethod
  def load_from_json(cls, filename):
    with open(filename, "r", encoding="utf-8") as file:
      data = json.load(file)

    hash_table = cls()

    for item in data:
      hash_table.put(item["key"], item["value"])

    return hash_table