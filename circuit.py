from manim import *

AND_SYM = "AND"
OR_SYM = ">=1"
XOR_SYM = "=1"

class HalfAdder(MovingCameraScene):
    def make_gate_box(self, label, pos, color=BLUE):
        box = RoundedRectangle(
            width=0.9,
            height=0.5,
            corner_radius=0.15,
            stroke_color=color,
            stroke_width=3,
            fill_opacity=0.08,
            fill_color=color,
        ).move_to(pos)
        text = Text(label, font_size=16, weight=BOLD).move_to(box)
        return VGroup(box, text)

    def make_input(self, label, pos, color=YELLOW):
        dot = Dot(pos, radius=0.08, color=color)
        txt = Text(label, font_size=12, weight=BOLD).next_to(dot, LEFT, buff=0.2)
        return VGroup(dot, txt)

    def make_output(self, label, pos, color=GREEN):
        dot = Dot(pos, radius=0.08, color=color)
        txt = Text(label, font_size=12, weight=BOLD).next_to(dot, RIGHT, buff=0.2)
        return VGroup(dot, txt)

    def construct(self):
        self.play(self.camera.frame.animate.set(width=20))
        title = Text("Half Adder", font_size=21, weight=BOLD).to_edge(UP)
        subtitle = Text("SUM = A XOR B,  CARRY = A AND B", font_size=12)
        subtitle.next_to(title, DOWN, buff=0.15)

        self.play(Write(title), FadeIn(subtitle, shift=DOWN))

        a = self.make_input("A", LEFT * 2 + UP * 0.8)
        b = self.make_input("B", LEFT * 2 + DOWN * 0.9)
        xor_gate = self.make_gate_box(XOR_SYM, ORIGIN + LEFT * 0.7 + DOWN * 0.9, BLUE)
        and_gate = self.make_gate_box(AND_SYM, ORIGIN + LEFT * 0.7 + UP * 0.8, PURPLE)

        sum_out = self.make_output("SUM", RIGHT * 2 + DOWN * 0.9)
        carry_out = self.make_output("CARRY", RIGHT * 2 + UP * 0.8)

        self.play(FadeIn(a), FadeIn(b), FadeIn(xor_gate), FadeIn(and_gate))
        self.play(FadeIn(sum_out), FadeIn(carry_out))

        a_src = a[0].get_right()
        b_src = b[0].get_right()
        xor_in = xor_gate[0].get_left()
        and_in = and_gate[0].get_left()
        sum_dst = sum_out[0].get_left()
        carry_dst = carry_out[0].get_left()
        xor_out = xor_gate[0].get_right()
        and_out = and_gate[0].get_right()

        a_line1 = Line(a_src, xor_in + UP * 0.14, color=YELLOW)
        a_line2 = Line(a_src, and_in + UP * 0.14, color=YELLOW)
        b_line1 = Line(b_src, xor_in + DOWN * 0.14, color=YELLOW)
        b_line2 = Line(b_src, and_in + DOWN * 0.14, color=YELLOW)

        xor_to_sum = Line(xor_out, sum_dst, color=GREEN)
        and_to_carry = Line(and_out, carry_dst, color=GREEN)

        self.play(Create(a_line1), Create(a_line2), Create(b_line1), Create(b_line2), run_time=1.5)
        self.play(Create(xor_to_sum), Create(and_to_carry), run_time=1.2)
        self.wait(2)
