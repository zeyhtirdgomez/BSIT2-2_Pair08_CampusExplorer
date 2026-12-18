import json
from pathlib import Path
import datetime as dt

def save_json(records, path):
    '''
    Saves records to a .json file in output directory
    '''
    output_dir = Path(path)
    output_dir.mkdir(parents=True, exist_ok=True)
    file_path = output_dir/"records.json"

    records["timestamp"] = str(dt.datetime.now())

    try: 
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(records, file, indent=2)

        # Instruction says to reopen 
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)

        if data != records:
            raise ValueError("Error: Mismatch on saved file and records given")

        print("Saved successfully.")
        
        return file_path
    except FileNotFoundError:
        raise

    except PermissionError:
        raise


if __name__ == "__main__":
    pass