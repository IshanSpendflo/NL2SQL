import json
import pandas as pd

# Examine the structure of the JSON files
def examine_json_structure(filename):
    print(f"\n=== Examining {filename} ===")
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
        
        if isinstance(data, list):
            print(f"Data is a list with {len(data)} items")
            if len(data) > 0:
                print("First item structure:")
                print(json.dumps(data[0], indent=2)[:500] + "...")
        else:
            print("Data is not a list")
            print("Structure:", type(data))
            
    except Exception as e:
        print(f"Error reading {filename}: {e}")

# Examine both files
examine_json_structure('dev.derivedrawvisitsentries.json')
examine_json_structure('dev.usagedirectorymappers.json') 