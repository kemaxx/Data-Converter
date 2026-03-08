import ijson
import json

def read_json(filepath):
    """Streams a massive JSON file using ijson."""
    # ijson usually works best with binary read mode ('rb')
    with open(filepath, "rb") as f:
        # Note: "item" is the prefix for a standard root array: [{}, {}]
        # If your JSON looks like {"items": [{}, {}]}, then "items.item" is correct!
        objects = ijson.items(f, "item")
        
        for row in objects:
            yield row

def write_json(filepath, row_iterator):
    """Writes an iterator to a standard JSON array iteratively."""
    try:
        # Grab the first object to start the file
        first_obj = next(row_iterator)
    except StopIteration:
        # If the iterator is completely empty, just write an empty array and exit
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("[]\n")
        return

    with open(filepath, "w", encoding="utf-8", newline="") as f:
        f.write("[\n")
        
        # 1. Write the first object WITHOUT a comma before it
        f.write(json.dumps(first_obj, indent=2))
        
        # 2. Loop through the rest of the iterator
        for row in row_iterator:
            f.write(",\n") # Add the comma for the PREVIOUS object
            f.write(json.dumps(row, indent=2)) # Write the CURRENT object
            
        f.write("\n]\n")