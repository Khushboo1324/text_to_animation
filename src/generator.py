"""Generate Manim code from structured animation specifications."""

from typing import Dict, Any
from pathlib import Path
from .slm_schema import AnimationScene, AnimationObject, Animation


class ManimCodeGenerator:
    """Converts structured animation specs to Manim Python code."""
    
    def __init__(self, template_path: str = None):
        if template_path is None:
            template_path = Path(__file__).parent / "templates" / "scene_template.py.txt"
        
        with open(template_path, 'r') as f:
            self.template = f.read()
    
    def generate(self, scene: AnimationScene) -> str:
        """Generate Manim scene code from AnimationScene."""
        
        # Generate object creation code
        objects_code = self._generate_objects(scene.objects)
        
        # Generate animation code
        animations_code = self._generate_animations(scene.animations)
        
        # Fill template
        code = self.template.format(
            background_color=scene.background_color.upper(),
            objects_code=objects_code,
            animations_code=animations_code
        )
        
        return code
    
    def _generate_objects(self, objects: list[AnimationObject]) -> str:
        """Generate code for creating Manim objects."""
        lines = []
        for obj in objects:
            if obj.type == "circle":
                lines.append(f"        circle = Circle(color={obj.color.upper()}).scale({obj.scale})")
                lines.append(f"        circle.move_to({list(obj.position)})")
            elif obj.type == "square":
                lines.append(f"        square = Square(color={obj.color.upper()}).scale({obj.scale})")
                lines.append(f"        square.move_to({list(obj.position)})")
            elif obj.type == "text":
                lines.append(f"        text = Text('{obj.text_content}', color={obj.color.upper()})")
                lines.append(f"        text.move_to({list(obj.position)})")
        
        return "\n".join(lines)
    
    def _generate_animations(self, animations: list[Animation]) -> str:
        """Generate code for animations."""
        lines = []
        for anim in animations:
            if anim.type == "move":
                lines.append(f"        self.play({anim.target}.animate.move_to({list(anim.end_position)}), run_time={anim.duration})")
            elif anim.type == "scale":
                lines.append(f"        self.play({anim.target}.animate.scale({anim.scale_factor}), run_time={anim.duration})")
            elif anim.type == "color_change":
                lines.append(f"        self.play({anim.target}.animate.set_color({anim.color.upper()}), run_time={anim.duration})")
            elif anim.type == "fade_in":
                lines.append(f"        self.play(FadeIn({anim.target}), run_time={anim.duration})")
            elif anim.type == "fade_out":
                lines.append(f"        self.play(FadeOut({anim.target}), run_time={anim.duration})")
        
        return "\n".join(lines)
