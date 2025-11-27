from manim import *

class GeneratedScene(Scene):
    def construct(self):
        # Set background
        self.camera.background_color = BLACK
        
        # Create objects
        square = Square(color=YELLOW).scale(1.0)
        square.move_to([0.0, 0.0, 0.0])
        
        # Run animations
        self.play(square.animate.scale(2.0), run_time=1.5)
        self.play(square.animate.set_color(RED), run_time=1.0)
        
        # Wait at end
        self.wait()
