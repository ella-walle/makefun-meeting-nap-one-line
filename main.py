import os
import sys

def write_entry():
    entry = "Sorry, I wasn't asleep — I was giving the quarterly numbers a moment to sink in, and they sank me."
    
    # Try to write to /output/entry.txt first, fallback to ./output/entry.txt
    output_paths = ['/output/entry.txt', './output/entry.txt']
    
    for output_path in output_paths:
        try:
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(entry)
            print(f"Entry written to {output_path}")
            return
        except (OSError, IOError) as e:
            print(f"Failed to write to {output_path}: {e}", file=sys.stderr)
            continue
    
    # If all paths fail, print the entry to stdout
    print(entry)

if __name__ == "__main__":
    write_entry()