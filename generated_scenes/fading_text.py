from manim import *

class GeneratedScene(Scene):
    def construct(self):
        # Set background
        self.camera.background_color = BLACK
        
        # Create objects
        text = Text('Hello World!', color=WHITE)
        text.move_to([0, 0, 0])
        
        # Run animations
        self.play(FadeIn(text), run_time=1.5)
        
        # Wait at end
        self.wait()
