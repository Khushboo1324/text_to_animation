"""Validate dataset files against the schema."""

import json
import sys
from pathlib import Path
from pydantic import ValidationError

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.slm_schema import AnimationScene


def validate_jsonl(file_path: Path):
    """Validate a JSONL dataset file."""
    
    errors = []
    valid_count = 0
    
    with open(file_path, 'r') as f:
        for line_num, line in enumerate(f, 1):
            try:
                data = json.loads(line)
                
                # Validate animation structure
                if 'animation' in data:
                    AnimationScene(**data['animation'])
                    valid_count += 1
                else:
                    errors.append(f"Line {line_num}: Missing 'animation' field")
                    
            except json.JSONDecodeError as e:
                errors.append(f"Line {line_num}: Invalid JSON - {e}")
            except ValidationError as e:
                errors.append(f"Line {line_num}: Schema validation failed - {e}")
    
    return valid_count, errors


def main():
    """Main validation function."""
    
    if len(sys.argv) < 2:
        print("Usage: python validate_dataset.py <jsonl_file>")
        sys.exit(1)
    
    file_path = Path(sys.argv[1])
    
    if not file_path.exists():
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    
    print(f"Validating {file_path}...")
    valid_count, errors = validate_jsonl(file_path)
    
    print(f"\nResults:")
    print(f"  Valid entries: {valid_count}")
    print(f"  Errors: {len(errors)}")
    
    if errors:
        print("\nErrors found:")
        for error in errors[:10]:  # Show first 10 errors
            print(f"  - {error}")
        
        if len(errors) > 10:
            print(f"  ... and {len(errors) - 10} more errors")
        
        sys.exit(1)
    else:
        print("\n✓ All entries are valid!")


if __name__ == "__main__":
    main()
