"""Export Pydantic schema to JSON Schema format."""

import json
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.slm_schema import AnimationScene


def export_schema(output_path: Path):
    """Export the AnimationScene schema to JSON Schema."""
    
    # Get JSON schema from Pydantic model
    schema = AnimationScene.model_json_schema()
    
    # Write to file
    with open(output_path, 'w') as f:
        json.dump(schema, f, indent=2)
    
    print(f"Schema exported to {output_path}")
    print(f"Schema contains {len(schema.get('properties', {}))} top-level properties")


def main():
    """Main export function."""
    
    # Default output path
    output_path = Path(__file__).parent.parent / "schema" / "slm_json_schema.json"
    
    # Allow custom output path
    if len(sys.argv) > 1:
        output_path = Path(sys.argv[1])
    
    # Ensure directory exists
    output_path.parent.mkdir(exist_ok=True, parents=True)
    
    export_schema(output_path)
    
    print("\n✓ Schema export complete!")


if __name__ == "__main__":
    main()
