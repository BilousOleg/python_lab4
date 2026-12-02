import pickle

def serialize_to_pickle(obj: object, filename):
  with open(filename, "wb") as file:
    pickle.dump(obj, file, protocol=pickle.HIGHEST_PROTOCOL)

def parse_from_pickle(filename):
  with open(filename, "rb") as file:
    return pickle.load(file)