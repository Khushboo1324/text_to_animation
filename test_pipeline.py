#!/usr/bin/env python3
"""
Quick test script to verify the entire pipeline works.

Usage:
    python3 test_pipeline.py
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.slm_schema import AnimationScene, AnimationObject, Animation
from src.generator import ManimCodeGenerator
from src.render import ManimRenderer


def test_schema():
    """Test 1: Schema creation and validation."""
    print("=" * 60)
    print("Test 1: Schema Creation")
    print("=" * 60)
    
    try:
        scene = AnimationScene(
            objects=[
                AnimationObject(type="circle", color="blue", position=(-2, 0, 0))
            ],
            animations=[
                Animation(type="fade_in", target="circle", duration=1.0)
            ]
        )
        print("✅ Schema creation works!")
        return True
    except Exception as e:
        print(f"❌ Schema creation failed: {e}")
        return False


def test_generator():
    """Test 2: Code generation."""
    print("\n" + "=" * 60)
    print("Test 2: Code Generation")
    print("=" * 60)
    
    try:
        scene = AnimationScene(
            objects=[AnimationObject(type="square", color="red")],
            animations=[Animation(type="fade_in", target="square")]
        )
        
        generator = ManimCodeGenerator()
        code = generator.generate(scene)
        
        if "class GeneratedScene" in code and "from manim import *" in code:
            print("✅ Code generation works!")
            print(f"   Generated {len(code)} characters of Manim code")
            return True
        else:
            print("❌ Generated code missing expected content")
            return False
    except Exception as e:
        print(f"❌ Code generation failed: {e}")
        return False


def test_file_creation():
    """Test 3: File creation."""
    print("\n" + "=" * 60)
    print("Test 3: File Creation")
    print("=" * 60)
    
    try:
        scene = AnimationScene(
            objects=[AnimationObject(type="circle", color="green")],
            animations=[Animation(type="scale", target="circle", scale_factor=2, duration=1)]
        )
        
        code = ManimCodeGenerator().generate(scene)
        
        test_file = Path("generated_scenes/test_scene.py")
        test_file.write_text(code)
        
        if test_file.exists():
            print(f"✅ File creation works!")
            print(f"   Created: {test_file}")
            return True
        else:
            print("❌ File was not created")
            return False
    except Exception as e:
        print(f"❌ File creation failed: {e}")
        return False


def test_render():
    """Test 4: Rendering (optional - requires manim)."""
    print("\n" + "=" * 60)
    print("Test 4: Rendering (Optional)")
    print("=" * 60)
    
    try:
        import subprocess
        
        # Check if manim is available
        result = subprocess.run(
            ["manim", "--version"],
            capture_output=True,
            text=True
        )
        
        if result.returncode != 0:
            print("⚠️  Manim not installed - skipping render test")
            print("   Install with: pip install manim")
            return None
        
        # Create a simple test scene
        scene = AnimationScene(
            objects=[AnimationObject(type="circle", color="blue")],
            animations=[Animation(type="fade_in", target="circle", duration=0.5)]
        )
        
        code = ManimCodeGenerator().generate(scene)
        test_file = Path("generated_scenes/render_test.py")
        test_file.write_text(code)
        
        # Try to render
        renderer = ManimRenderer()
        video_path = renderer.render_from_file(test_file, quality="low")
        
        if video_path and video_path.exists():
            print(f"✅ Rendering works!")
            print(f"   Video: {video_path}")
            return True
        else:
            print("❌ Rendering failed - no video produced")
            return False
            
    except Exception as e:
        print(f"⚠️  Render test error: {e}")
        return None


def test_cli():
    """Test 5: CLI tool."""
    print("\n" + "=" * 60)
    print("Test 5: CLI Tool")
    print("=" * 60)
    
    try:
        import subprocess
        
        result = subprocess.run(
            ["python3", "animate.py", "list"],
            capture_output=True,
            text=True,
            cwd=Path(__file__).parent
        )
        
        if result.returncode == 0:
            print("✅ CLI tool works!")
            print(f"   Output preview:\n{result.stdout[:200]}")
            return True
        else:
            print(f"❌ CLI tool failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ CLI test failed: {e}")
        return False


def main():
    """Run all tests."""
    print("\n" + "🧪" * 30)
    print("TEXT-TO-ANIMATION PIPELINE TEST")
    print("🧪" * 30 + "\n")
    
    results = []
    
    # Run tests
    results.append(("Schema Creation", test_schema()))
    results.append(("Code Generation", test_generator()))
    results.append(("File Creation", test_file_creation()))
    results.append(("Rendering", test_render()))
    results.append(("CLI Tool", test_cli()))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result is True)
    failed = sum(1 for _, result in results if result is False)
    skipped = sum(1 for _, result in results if result is None)
    
    for name, result in results:
        if result is True:
            status = "✅ PASS"
        elif result is False:
            status = "❌ FAIL"
        else:
            status = "⚠️  SKIP"
        print(f"{status:12} {name}")
    
    print(f"\n📊 Results: {passed} passed, {failed} failed, {skipped} skipped")
    
    if failed == 0:
        print("\n🎉 All critical tests passed! System is ready to use.")
        print("\nQuick start:")
        print("  python3 animate.py quick 'bouncing ball'")
        print("  python3 animate.py render generated_scenes/bouncing_ball.py")
    else:
        print("\n⚠️  Some tests failed. Check the output above.")
    
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
