import json
from rich.console import Console
from structures import MyHashTable, BSTree
from serialize import serialize_to_pickle, parse_from_pickle

console = Console()
console.print("[green]Modules successfully imported[/green]")

def handle_error(error):
  console.print(f"[red]Error: {error}[/red]")

def test_hash_table():
  console.print("\n[yellow]Starting hash table testing[/yellow]")

  hash_table = MyHashTable()
  console.print("[green]MyHashTable instance successfully created[/green]")

  hash_table["apple"] = 10
  hash_table["banana"] = 20
  hash_table["orange"] = 30

  console.print("[green]Elements inserted successfully[/green]")

  console.print(f"Value apple: {hash_table['apple']}")
  console.print(f"Elements count: {len(hash_table)}")

  console.print("[yellow]Starting element removal testing[/yellow]")
  hash_table.remove("banana")

  console.print("[green]Element banana deleted successfully[/green]")

  try:
    hash_table.get("banana")
  except KeyError:
    console.print("[red]Error: key banana is not found[/red]")

  console.print("[yellow]Hash table content[/yellow]")
  for key, value in hash_table.items():
    console.print(f"{key}: {value}")

  # json
  filename = "hash_table.json"

  console.print("[yellow]Saving hash table to json[/yellow]")
  hash_table.save_to_json(filename)

  console.print("[yellow]Loading hash table from json[/yellow]")
  loaded_hash_table = hash_table.load_from_json(filename)

  console.print("[yellow]Loaded hash table content[/yellow]")
  for key, value in loaded_hash_table.items():
    console.print(f"{key}: {value}")

  # pickle
  pickle_filename = "hash_table.pkl"

  console.print("[yellow]Saving hash table to pickle[/yellow]")
  serialize_to_pickle(hash_table, pickle_filename)

  console.print("[yellow]Loading hash table from pickle[/yellow]")
  parsed_hash_table = parse_from_pickle(pickle_filename)

  print(parsed_hash_table.table)
  #console.print("[yellow]Parsed hash table content[/yellow]")
  #for key, value in parsed_hash_table.items():
    #console.print(f"{key}: {value}")

def test_bst():
  console.print("\n[yellow]Starting binary search tree testing[/yellow]")

  tree = BSTree()
  console.print("[green]BSTree instance successfully created[/green]")

  tree.insert(50, "Fifty")
  tree.insert(30, "Thirty")
  tree.insert(70, "Seventy")
  tree.insert(20, "Twenty")
  tree.insert(40, "Forty")
  tree.insert(60, "Sixty")
  tree.insert(80, "Eighty")

  console.print("[green]Elements inserted successfully[/green]")

  console.print(f"Value of key 40: {tree.search(40)}")
  console.print(f"Min element: {tree.find_min()}")
  console.print(f"Max element: {tree.find_max()}")
  console.print(f"Tree height: {tree.get_height()}")

  console.print("[yellow]Beginning of a tree inorder traversal[/yellow]")
  for key, value in tree.inorder_traversal():
    console.print(f"{key}: {value}")

  console.print(f"Tree is a valid BST: {tree.is_valid_bst()}")

  console.print("[yellow]Starting element removal testing[/yellow]")
  tree.delete(30)

  console.print("[green]Element with key 30 successfully deleted[/green]")

  try:
    tree.search(30)
  except KeyError:
    console.print("[red]Error: key 30 is not found[/red]")

if __name__ == "__main__":
  try:
    test_hash_table()
    test_bst()

  except FileNotFoundError as error:
    handle_error(error)

  except json.JSONDecodeError as error:
    handle_error(error)

  except OSError as error:
    handle_error(error)

  except Exception as error:
    console.print(f"[red]Unexpected error: {error}[/red]")