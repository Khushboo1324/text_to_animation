"""Render Manim animations using the Manim CLI."""

import subprocess
import tempfile
from pathlib import Path
from typing import Optional


class ManimRenderer:
    """Handles rendering of Manim scene code to video."""
    
    def __init__(self, output_dir: str = "./media"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True)
    
    def render(
        self,
        scene_code: str,
        scene_name: str = "GeneratedScene",
        quality: str = "medium",
        format: str = "mp4"
    ) -> Optional[Path]:
        """
        Render a Manim scene from Python code.
        
        Args:
            scene_code: Python code containing the Manim scene
            scene_name: Name of the scene class to render
            quality: Render quality (low, medium, high)
            format: Output format (mp4, gif, png)
        
        Returns:
            Path to the rendered file, or None if rendering failed
        """
        
        # Create temporary Python file
        with tempfile.NamedTemporaryFile(
            mode='w',
            suffix='.py',
            delete=False,
            dir=self.output_dir
        ) as f:
            f.write(scene_code)
            temp_file = Path(f.name)
        
        try:
            # Build manim command
            quality_flags = {
                "low": "-ql",
                "medium": "-qm",
                "high": "-qh"
            }
            
            cmd = [
                "manim",
                quality_flags.get(quality, "-qm"),
                str(temp_file),
                scene_name
            ]
            
            # Run manim
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                cwd=self.output_dir
            )
            
            if result.returncode != 0:
                print(f"Manim rendering failed: {result.stderr}")
                return None
            
            # Find output file
            # Manim typically outputs to media/videos/<filename>/<quality>/
            output_pattern = self.output_dir / "videos" / temp_file.stem / quality / f"*.{format}"
            output_files = list(self.output_dir.glob(str(output_pattern).replace(str(self.output_dir) + "/", "")))
            
            if output_files:
                return output_files[0]
            
            return None
            
        finally:
            # Clean up temporary file
            temp_file.unlink(missing_ok=True)
    
    def render_from_file(
        self,
        scene_file: Path,
        scene_name: str = "GeneratedScene",
        quality: str = "medium"
    ) -> Optional[Path]:
        """Render a Manim scene from a file directly using CLI."""
        
        # Build manim command
        quality_flags = {
            "low": "-ql",
            "medium": "-qm",
            "high": "-qh"
        }
        
        cmd = [
            "manim",
            quality_flags.get(quality, "-qm"),
            str(scene_file),
            scene_name
        ]
        
        try:
            # Run manim directly on the file
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                cwd=Path.cwd()
            )
            
            if result.returncode != 0:
                print(f"Manim error output:")
                print(result.stderr)
                if result.stdout:
                    print(result.stdout)
                return None
            
            # Find output file
            # Manim outputs to media/videos/<scene_file_name>/<quality>/
            scene_name_path = scene_file.stem
            quality_dir = {
                "low": "480p15",
                "medium": "720p30",
                "high": "1080p60"
            }.get(quality, "720p30")
            
            output_dir = Path("media/videos") / scene_name_path / quality_dir
            
            if output_dir.exists():
                mp4_files = list(output_dir.glob("*.mp4"))
                if mp4_files:
                    return mp4_files[0]
            
            print(f"Could not find output video in {output_dir}")
            return None
            
        except FileNotFoundError:
            print("❌ Manim not found. Install with: pip install manim")
            return None
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            import traceback
            traceback.print_exc()
            return None
