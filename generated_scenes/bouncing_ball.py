from manim import *

class GeneratedScene(Scene):
    def construct(self):
        # Set background
        self.camera.background_color = BLACK
        
        # Create objects
        circle = Circle(color=BLUE).scale(1.0)
        circle.move_to([0.0, 3.0, 0.0])
        
        # Run animations
        self.play(circle.animate.move_to([0.0, -3.0, 0.0]), run_time=1.0)
        self.play(circle.animate.move_to([0.0, 3.0, 0.0]), run_time=1.0)
        
        # Wait at end
        self.wait()
