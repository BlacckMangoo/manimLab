from manim import *

class CircleScene(Scene):
    def construct(self):
        # Create a circle
        circle = Circle()
        
        # Create a square
        square = Square()

        # Set the color of shapes
        circle.set_fill(BLUE, opacity=0.5)
        square.set_fill(RED, opacity=0.5)

        # Add animations
        self.play(Create(square))
        self.play(Transform(square, circle))
        
        # Wait for 2 seconds at the end
        self.wait(2)
