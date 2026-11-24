from datetime import datetime
from binary_search_tree import BinarySearchTree

test_data = [
  (datetime(2023, 10, 5, 14, 20), {"amount": 500, "desc": "Оплата кафе"}),
  (datetime(2023, 10, 1, 0, 5), {"amount": 150, "desc": "Netflix Subscription"}),
  (datetime(2023, 10, 10, 9, 0), {"amount": 12000, "desc": "Зарплата"}),
  (datetime(2023, 10, 3, 18, 45), {"amount": 800, "desc": "Продукти (Сільпо)"}),
  (datetime(2023, 10, 8, 12, 30), {"amount": 2100, "desc": "Комунальніплатежі"}),
  (datetime(2023, 10, 2, 11, 15), {"amount": 300, "desc": "Таксі"}),
  (datetime(2023, 10, 9, 21, 0), {"amount": 450, "desc": "Аптека"}),
  (datetime(2023, 10, 6, 17, 10), {"amount": 1200, "desc": "Бензин"}),
  ]

registry = BinarySearchTree()

for dt, info in test_data:
  ts = dt.timestamp()
  registry.insert(ts, info)
  print(f"Додано: {dt.strftime('%Y-%m-%d %H:%M')} | {info['desc']}")

for ts, info in registry.inorder_traversal():
  dt = datetime.fromtimestamp(ts)
  print(f"[{dt.strftime('%Y-%m-%d %H:%M')}] {info['desc']}: {info['amount']}")

min_ts, min_info = registry.find_min()
max_ts, max_info = registry.find_max()

print(f"Найперша подія: {datetime.fromtimestamp(min_ts).strftime('%Y-%m-%d %H:%M')} ({min_info['desc']})")
print(f"Остання подія: {datetime.fromtimestamp(max_ts).strftime('%Y-%m-%d %H:%M')} ({max_info['desc']})")

print("\n--- Пошук за період (з 4 по 7 жовтня) ---")
start_period = datetime(2023, 10, 4, 0, 0).timestamp()
end_period = datetime(2023, 10, 7, 23, 59).timestamp()

for ts, info in registry.find_range(start_period, end_period):
  dt = datetime.fromtimestamp(ts)
  print(f"В діапазоні: {dt.strftime('%Y-%m-%d')} -> {info['desc']}")

print(f"Поточна висота дерева: {registry.get_height()}")

delete_ts = test_data[4][0].timestamp()

registry.delete(delete_ts)

print(f"Транзакцію за 8 жовтня видалено. Нова висота: {registry.get_height()}")

if registry.is_valid_bst():
  print("Дерево відповідає властивостям BST.")
else:
  print("Порушено структуру дерева пошуку.")