from my_hash_table import MyHashTable

table = MyHashTable(capacity=7)

table["apple"] = 10
table["banana"] = 20
table["cherry"] = 30
print(table['apple'])

print(len(table)) 

table["apple"] = 100
print(table['apple'])

table.remove("banana")

print(table['cherry'])

keys_found = []

for key in table:
  keys_found.append(key)
print(keys_found) 

table["date"] = 40
table["elderberry"] = 50
table["fig"] = 60

print(table.capacity)
print(table['cherry'])