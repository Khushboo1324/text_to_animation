#!/usr/bin/env python3
"""
Demo script to generate Manim code from schema.
Shows three methods:
1. Create schema manually in Python
2. Load from JSONL dataset
3. Generate and save Manim scene file

Usage:
    python demo_generator.py
"""

import json
from pathlib import Path
from src.slm_schema import AnimationScene, AnimationObject, Animation
from src.generator import ManimCodeGenerator


def example_1_manual_creation():
    """Example 1: Create animation schema manually in Python."""
    print("=" * 60)
    print("Example 1: Manual Schema Creation")
    print("=" * 60)
    
    # Create a simple animation: circle moves from left to right
    scene = AnimationScene(
        objects=[
            AnimationObject(
                type="circle",
                color="blue",
                position=(-3, 0, 0),
                scale=1.0
            )
        ],
        animations=[
            Animation(
                type="move",
                target="circle",
                end_position=(3, 0, 0),
                duration=2.0
            )
        ],
        background_color="black"
    )
    
    # Generate Manim code
    generator = ManimCodeGenerator()
    manim_code = generator.generate(scene)
    
    print("\nGenerated Manim Code:")
    print("-" * 60)
    print(manim_code)
    print("-" * 60)
    
    return manim_code


def example_2_from_jsonl():
    """Example 2: Load animation from JSONL dataset."""
    print("\n" + "=" * 60)
    print("Example 2: Load from JSONL Dataset")
    print("=" * 60)
    
    jsonl_path = Path("data/examples.cleaned.jsonl")
    
    if not jsonl_path.exists():
        print(f"❌ File not found: {jsonl_path}")
        return None
    
    # Read first example from JSONL
    with open(jsonl_path, 'r') as f:
        first_line = f.readline()
        data = json.loads(first_line)
    
    print(f"\nPrompt: {data['prompt']}")
    print(f"Animation data: {json.dumps(data['animation'], indent=2)}")
    
    # Parse into Pydantic schema
    scene = AnimationScene(**data['animation'])
    
    # Generate Manim code
    generator = ManimCodeGenerator()
    manim_code = generator.generate(scene)
    
    print("\nGenerated Manim Code:")
    print("-" * 60)
    print(manim_code)
    print("-" * 60)
    
    return manim_code


def example_3_complex_scene():
    """Example 3: Create a more complex multi-object scene."""
    print("\n" + "=" * 60)
    print("Example 3: Complex Multi-Object Scene")
    print("=" * 60)
    
    # Create a scene with multiple objects and animations
    scene = AnimationScene(
        objects=[
            AnimationObject(type="circle", color="blue", position=(-4, 2, 0)),
            AnimationObject(type="square", color="red", position=(4, 2, 0)),
            AnimationObject(type="text", color="white", position=(0, -2, 0), text_content="Hello Manim!")
        ],
        animations=[
            Animation(type="fade_in", target="circle", duration=1.0),
            Animation(type="fade_in", target="square", duration=1.0),
            Animation(type="move", target="circle", end_position=(0, 0, 0), duration=2.0),
            Animation(type="move", target="square", end_position=(0, 0, 0), duration=2.0),
            Animation(type="scale", target="circle", scale_factor=2.0, duration=1.5),
            Animation(type="color_change", target="square", color="yellow", duration=1.5),
            Animation(type="fade_in", target="text", duration=1.0),
        ],
        background_color="black"
    )
    
    generator = ManimCodeGenerator()
    manim_code = generator.generate(scene)
    
    print("\nGenerated Manim Code:")
    print("-" * 60)
    print(manim_code)
    print("-" * 60)
    
    return manim_code


def example_4_save_and_render():
    """Example 4: Save generated code to file (ready for rendering)."""
    print("\n" + "=" * 60)
    print("Example 4: Save Manim Scene File")
    print("=" * 60)
    
    # Create a simple scene
    scene = AnimationScene(
        objects=[
            AnimationObject(type="square", color="yellow", position=(0, 0, 0), scale=1)
        ],
        animations=[
            Animation(type="scale", target="square", scale_factor=2, duration=1.5),
            Animation(type="color_change", target="square", color="red", duration=1.0),
        ],
        background_color="black"
    )
    
    # Generate code
    generator = ManimCodeGenerator()
    manim_code = generator.generate(scene)
    
    # Save to file
    output_dir = Path("generated_scenes")
    output_dir.mkdir(exist_ok=True)
    
    scene_file = output_dir / "my_scene.py"
    scene_file.write_text(manim_code)
    
    print(f"\n✅ Saved Manim scene to: {scene_file}")
    print("\nTo render this scene, run:")
    print(f"    manim -pql {scene_file} GeneratedScene")
    print("\nQuality options:")
    print("    -ql  = low quality (faster)")
    print("    -qm  = medium quality")
    print("    -qh  = high quality (slower)")
    print("    -p   = preview after rendering")
    
    return scene_file


def main():
    """Run all examples."""
    print("\n🎬 Manim Code Generator Demo\n")
    
    # Run examples
    example_1_manual_creation()
    example_2_from_jsonl()
    example_3_complex_scene()
    scene_file = example_4_save_and_render()
    
    print("\n" + "=" * 60)
    print("✅ Demo Complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Install manim: pip install manim")
    print(f"2. Render the scene: manim -pql {scene_file} GeneratedScene")
    print("3. Or use the API: uvicorn src.api:app --reload")
    print("4. Add more examples to data/examples.cleaned.jsonl")
    print("\n")


if __name__ == "__main__":
    main()
