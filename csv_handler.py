import csv
import chardet

def get_encoding(filename, sample_size=1000):
    with open(filename,"rb") as f:
        sample_bytes = f.read(sample_size)
        encoder = chardet.detect(sample_bytes)
        return encoder["encoding"] or "utf-8"

def infer_type(value):
    if not value:
        return None 
    
    value = value.strip().lower()
    if value in ("yes","true","1"): return True
    if value in ("false","no","0"): return False
    
    try:
        return int(value)
    except ValueError:
        try:
            return float(value)
        except ValueError:
            return value
        

def read_csv(filename):
    with open(filename,"r",encoding=get_encoding(filename),errors="replace") as f:
        reader = csv.DictReader(f)
        for row in reader:
            yield {k:infer_type(v) for k,v in row.items()}

def write_csv(filename,row_iterator):
    try:
        first_row = next(row_iterator)
    except StopIteration:
        raise

    with open(filename,"w", encoding='utf-8', newline='') as f:
        
        writer = csv.DictWriter(f,fieldnames=first_row.keys())
        writer.writeheader()
        writer.writerow(first_row)

        for row in row_iterator:
            writer.writerow(row)

    return True
        
         
