#!/usr/bin/env python3
"""
Simple CLI to create animations from JSON schema.

Usage:
    python animate.py --help
    python animate.py create "circle moves right" --output my_anim.py
    python animate.py render generated_scenes/my_scene.py
    python animate.py quick "bouncing ball"
"""

import argparse
import json
import sys
from pathlib import Path

from src.slm_schema import AnimationScene, AnimationObject, Animation
from src.generator import ManimCodeGenerator
from src.render import ManimRenderer


def create_from_schema(schema_dict: dict, output_path: str) -> str:
    """Create Manim code from schema dictionary."""
    scene = AnimationScene(**schema_dict)
    generator = ManimCodeGenerator()
    code = generator.generate(scene)
    
    if output_path:
        Path(output_path).write_text(code)
        print(f"✅ Created: {output_path}")
    
    return code


def create_from_file(jsonl_path: str, line_number: int, output_path: str):
    """Create animation from a line in JSONL dataset."""
    with open(jsonl_path, 'r') as f:
        for i, line in enumerate(f, 1):
            if i == line_number:
                data = json.loads(line)
                schema = data.get('animation', data)
                return create_from_schema(schema, output_path)
    
    print(f"❌ Line {line_number} not found in {jsonl_path}")
    return None


def render_scene(scene_path: str, quality: str = "medium", preview: bool = True):
    """Render a Manim scene file."""
    renderer = ManimRenderer()
    
    print(f"🎬 Rendering {scene_path} with {quality} quality...")
    print(f"This may take a moment...\n")
    
    video_path = renderer.render_from_file(
        Path(scene_path),
        quality=quality
    )
    
    if video_path:
        print(f"\n✅ Success! Video saved to: {video_path}")
        if preview:
            print(f"🎥 Opening video...")
            import subprocess
            subprocess.run(["open", str(video_path)])
        return True
    else:
        print("\n❌ Rendering failed")
        print("\nTroubleshooting:")
        print("1. Try running manim directly: manim -pql", scene_path, "GeneratedScene")
        print("2. Check if manim is installed: pip install manim")
        print("3. Check the scene file for syntax errors")
        return False


def quick_animation(description: str):
    """Quick common animations."""
    templates = {
        "bouncing ball": {
            "objects": [{"type": "circle", "color": "blue", "position": [0, 3, 0]}],
            "animations": [
                {"type": "move", "target": "circle", "end_position": [0, -3, 0], "duration": 1},
                {"type": "move", "target": "circle", "end_position": [0, 3, 0], "duration": 1}
            ]
        },
        "fading text": {
            "objects": [{"type": "text", "text_content": "Hello World!", "color": "white"}],
            "animations": [{"type": "fade_in", "target": "text", "duration": 1.5}]
        },
        "spinning square": {
            "objects": [{"type": "square", "color": "green"}],
            "animations": [
                {"type": "fade_in", "target": "square", "duration": 0.5},
                {"type": "rotate", "target": "square", "angle": 360, "duration": 2}
            ]
        },
        "color change": {
            "objects": [{"type": "circle", "color": "blue"}],
            "animations": [
                {"type": "fade_in", "target": "circle", "duration": 0.5},
                {"type": "color_change", "target": "circle", "color": "red", "duration": 1.5}
            ]
        }
    }
    
    template = templates.get(description.lower())
    if not template:
        print(f"❌ Unknown template: {description}")
        print(f"Available templates: {', '.join(templates.keys())}")
        return None
    
    output = f"generated_scenes/{description.replace(' ', '_')}.py"
    return create_from_schema(template, output)


def list_scenes():
    """List all generated scenes."""
    scenes_dir = Path("generated_scenes")
    if not scenes_dir.exists():
        print("No scenes directory found")
        return
    
    scenes = list(scenes_dir.glob("*.py"))
    if not scenes:
        print("No scenes found in generated_scenes/")
        return
    
    print("\n📁 Generated Scenes:")
    for i, scene in enumerate(scenes, 1):
        size = scene.stat().st_size
        print(f"  {i}. {scene.name} ({size} bytes)")
    print()


def main():
    parser = argparse.ArgumentParser(
        description="Text-to-Animation CLI Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Create from JSON
  python animate.py create '{"objects": [...], "animations": [...]}'
  
  # Use a template
  python animate.py quick "bouncing ball"
  
  # Render a scene
  python animate.py render generated_scenes/my_scene.py
  
  # Load from dataset
  python animate.py from-dataset data/examples.cleaned.jsonl --line 1
  
  # List all scenes
  python animate.py list
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to run')
    
    # Create command
    create_parser = subparsers.add_parser('create', help='Create animation from JSON schema')
    create_parser.add_argument('schema', help='JSON schema string or file path')
    create_parser.add_argument('-o', '--output', default='generated_scenes/custom.py',
                              help='Output file path')
    
    # Quick command
    quick_parser = subparsers.add_parser('quick', help='Use a quick template')
    quick_parser.add_argument('template', 
                             choices=['bouncing ball', 'fading text', 'spinning square', 'color change'],
                             help='Template name')
    
    # Render command
    render_parser = subparsers.add_parser('render', help='Render a Manim scene')
    render_parser.add_argument('scene', help='Path to scene file')
    render_parser.add_argument('-q', '--quality', choices=['low', 'medium', 'high'],
                              default='medium', help='Render quality')
    render_parser.add_argument('--no-preview', action='store_true',
                              help='Don\'t open video after rendering')
    
    # From dataset command
    dataset_parser = subparsers.add_parser('from-dataset', help='Create from JSONL dataset')
    dataset_parser.add_argument('file', help='Path to JSONL file')
    dataset_parser.add_argument('-l', '--line', type=int, default=1,
                               help='Line number to use')
    dataset_parser.add_argument('-o', '--output', default='generated_scenes/from_dataset.py',
                               help='Output file path')
    
    # List command
    subparsers.add_parser('list', help='List all generated scenes')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    try:
        if args.command == 'create':
            # Try as JSON first, then as file
            try:
                schema = json.loads(args.schema)
            except json.JSONDecodeError:
                if Path(args.schema).exists():
                    schema = json.loads(Path(args.schema).read_text())
                else:
                    print("❌ Invalid JSON schema")
                    return
            
            create_from_schema(schema, args.output)
            print(f"\nTo render: python animate.py render {args.output}")
        
        elif args.command == 'quick':
            code = quick_animation(args.template)
            if code:
                output = f"generated_scenes/{args.template.replace(' ', '_')}.py"
                print(f"\nTo render: python animate.py render {output}")
        
        elif args.command == 'render':
            render_scene(args.scene, args.quality, not args.no_preview)
        
        elif args.command == 'from-dataset':
            create_from_file(args.file, args.line, args.output)
            print(f"\nTo render: python animate.py render {args.output}")
        
        elif args.command == 'list':
            list_scenes()
    
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
