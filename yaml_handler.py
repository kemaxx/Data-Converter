import yaml

def read_yaml(filepath):
    """Reads a YAML file and yields items."""
    with open(filepath, mode='r', encoding='utf-8') as f:
        data = yaml.safe_load(f)
        # Handle both list-based YAML and dict-based YAML
        if isinstance(data, list):
            for item in data: yield item
        else:
            yield data

# def write_yaml(filepath, data_iterator):
#     """Writes an iterator of dictionaries to a YAML file."""
#     # Convert iterator back to list for yaml.safe_dump
#     data = list(data_iterator)
#     with open(filepath, mode='w', encoding='utf-8') as f:
#         yaml.safe_dump(data, f, default_flow_style=False, sort_keys=False)


import yaml

def write_yaml(filepath, data_iterator):
    """
    Writes an iterator of dictionaries to a YAML file iteratively.
    Maintains O(1) memory footprint!
    """
    with open(filepath, mode='w', encoding='utf-8') as f:
        for row in data_iterator:
            # We wrap the single row in a list: [row]
            # PyYAML will format it perfectly as a single list item:
            # - key: value
            yaml_string = yaml.safe_dump([row], default_flow_style=False, sort_keys=False)
            
            # Write it straight to the hard drive and clear it from RAM
            f.write(yaml_string)