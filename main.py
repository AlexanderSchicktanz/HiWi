from manim import *


class CreateCircle(Scene):
    def construct(self):
        circle = Square()  # create a circle
        circle.set_fill(PINK, opacity=0.5)  # set the color and transparency
        self.play(Create(circle))  # show the circle on screen
        self.wait(0.5)
        circle.generate_target()
        circle.target.shift(RIGHT)
        self.play(
                MoveToTarget(circle),
                run_time = 0.1,
                rate_func = linear
        )
        self.wait()

class Points(Scene):
    def construct(self):
        points = []
        for x in range(-5,7):
            points.append(Dot(point=np.array([x/3+0.25, x*x/25-1, 0.0])))
        group = VGroup(*points)
        self.play(ShowIncreasingSubsets(group, run_time=1.0))
