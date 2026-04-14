from manim import *

class MUX(MovingCameraScene):
    def construct(self):
        self.play(self.camera.frame.animate.set(width=20))
        # Colors
        data_colors = [RED, GREEN, BLUE, YELLOW]
        active_outline = WHITE

        # Title
        title = Text("4-to-1 MUX", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))

        # MUX body
        mux = Polygon(
            [-1.2,  1.6, 0],
            [ 1.2,  1.0, 0],
            [ 1.2, -1.0, 0],
            [-1.2, -1.6, 0],
            fill_color=GRAY_E,
            fill_opacity=1,
            stroke_color=WHITE,
            stroke_width=2
        ).shift(RIGHT * 1.5)

        mux_label = Text("MUX", font_size=36, color=WHITE).move_to(mux.get_center())
        self.play(Create(mux), Write(mux_label))

        # Data inputs
        data_labels = VGroup()
        data_lines = VGroup()
        data_nodes = VGroup()

        y_positions = [2.1, 0.7, -0.7, -2.1]
        for i, (y, col) in enumerate(zip(y_positions, data_colors)):
            label = Text(f"D{i}", font_size=28, color=col).move_to(LEFT * 5 + UP * y)
            node = Dot(color=col).move_to(LEFT * 3.8 + UP * y)
            line = Line(node.get_center(), mux.get_left() + UP * (y * 0.55), color=col, stroke_width=5)
            data_labels.add(label)
            data_nodes.add(node)
            data_lines.add(line)

        self.play(
            LaggedStart(
                *[FadeIn(m) for m in [data_labels, data_nodes, data_lines]],
                lag_ratio=0.15
            )
        )

        c1_line = Line(RIGHT * 1 + DOWN * 2.5, RIGHT * 1 + DOWN * 1.5, color=WHITE, stroke_width=4)
        c0_line = Line(RIGHT * 2 + DOWN * 2.5, RIGHT * 2 + DOWN * 1.25, color=WHITE, stroke_width=4)

        # Control inputs
        c0_label = Text("S0", font_size=28, color=WHITE).next_to(c0_line, DOWN, buff=0.5)
        c1_label = Text("S1", font_size=28, color=WHITE).next_to(c1_line, DOWN, buff=0.5)

        self.play(Write(c0_label), Write(c1_label), Create(c0_line), Create(c1_line))

        # Output
        out_label = Text("Y", font_size=30, color=WHITE).move_to(RIGHT * 5.4)
        out_line = Line(mux.get_right(), RIGHT * 4.6, color=WHITE, stroke_width=5)
        out_dot = Dot(color=WHITE).move_to(RIGHT * 4.75)
        self.play(Write(out_label), Create(out_line), FadeIn(out_dot))

        # Control value display
        control_text = Text("S1 S0 = 00", font_size=32, color=WHITE).to_corner(DL)
        self.play(Write(control_text))

        # Active highlight circles
        highlights = VGroup(*[
            Circle(radius=0.36, color=WHITE, stroke_width=5).move_to(node.get_center())
            for node in data_nodes
        ])

        # Sequence: 00 -> D0, 01 -> D1, 10 -> D2, 11 -> D3
        states = [
            ("00", 0),
            ("01", 1),
            ("10", 2),
            ("11", 3),
        ]

        for bits, idx in states:
            new_text = Text(f"S1 S0 = {bits}", font_size=32, color=WHITE).to_corner(DL)
            selected_color = data_colors[idx]

            self.play(
                Transform(control_text, new_text),
                FadeIn(highlights[idx]),
                data_nodes[idx].animate.scale(1.25),
                data_labels[idx].animate.scale(1.15),
                data_lines[idx].animate.set_color(selected_color).set_stroke(width=8),
                out_line.animate.set_color(selected_color).set_stroke(width=7),
                out_dot.animate.set_color(selected_color),
                mux.animate.set_fill(GRAY_D),
                run_time=1.2
            )

            self.wait(0.7)

            self.play(
                FadeOut(highlights[idx]),
                data_nodes[idx].animate.scale(1/1.25),
                data_labels[idx].animate.scale(1/1.15),
                data_lines[idx].animate.set_color(selected_color).set_stroke(width=5),
                run_time=0.6
            )

        self.wait(1.5)

class DeMUX(MovingCameraScene):
    def construct(self):
        self.play(self.camera.frame.animate.set(width=20))

        # Colors
        output_colors = [WHITE] * 4
        input_color = RED
        active_color = RED
        active_outline = WHITE

        # Title
        title = Text("1-to-4 DeMUX", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))

        # DeMUX body
        demux = Polygon(
            [-1.2,  1.0, 0],
            [ 1.2,  1.6, 0],
            [ 1.2, -1.6, 0],
            [-1.2, -1.0, 0],
            fill_color=GRAY_E,
            fill_opacity=1,
            stroke_color=WHITE,
            stroke_width=2
        ).shift(LEFT * 1.5)

        demux_label = Text("DeMUX", font_size=36, color=WHITE).move_to(demux.get_center())
        self.play(Create(demux), Write(demux_label))

        # Outputs (initially white)
        output_labels = VGroup()
        output_lines = VGroup()
        output_nodes = VGroup()

        y_positions = [2.1, 0.7, -0.7, -2.1]
        for i, y in enumerate(y_positions):
            label = Text(f"Y{i}", font_size=28, color=WHITE).move_to(RIGHT * 5 + UP * y)
            node = Dot(color=WHITE, radius=0.12).move_to(RIGHT * 3.8 + UP * y)
            line = Line(demux.get_right() + UP * (y * 0.55), node.get_center(), color=WHITE, stroke_width=5)
            output_labels.add(label)
            output_nodes.add(node)
            output_lines.add(line)

        self.play(
            LaggedStart(
                *[FadeIn(m) for m in [output_labels, output_nodes, output_lines]],
                lag_ratio=0.15
            )
        )

        # Control inputs
        c1_line = Line(LEFT * 2 + DOWN * 2.5, LEFT * 2 + DOWN * 1.25, color=WHITE, stroke_width=4)
        c0_line = Line(LEFT * 1 + DOWN * 2.5, LEFT * 1 + DOWN * 1.5, color=WHITE, stroke_width=4)

        c0_label = Text("S0", font_size=28, color=WHITE).next_to(c0_line, DOWN, buff=0.5)
        c1_label = Text("S1", font_size=28, color=WHITE).next_to(c1_line, DOWN, buff=0.5)

        self.play(Write(c0_label), Write(c1_label), Create(c0_line), Create(c1_line))

        # Single red input
        input_label = Text("D", font_size=30, color=RED).move_to(LEFT * 5.4)
        input_line = Line(LEFT * 4.6, demux.get_left(), color=RED, stroke_width=7)
        input_dot = Dot(color=RED, radius=0.12).move_to(LEFT * 4.75)
        self.play(Write(input_label), Create(input_line), FadeIn(input_dot))

        # Control value display
        control_text = Text("S1 S0 = 00", font_size=32, color=WHITE).to_corner(DL).shift(2*LEFT+1*DOWN)
        self.play(Write(control_text))

        # Active highlight circles
        highlights = VGroup(*[
            Circle(radius=0.36, color=RED, stroke_width=5, stroke_opacity=0).move_to(node.get_center())
            for node in output_nodes
        ])

        # Sequence: 00 -> Y0, 01 -> Y1, 10 -> Y2, 11 -> Y3
        states = [
            ("00", 0),
            ("01", 1),
            ("10", 2),
            ("11", 3),
        ]

        for bits, idx in states:
            new_text = Text(f"S1 S0 = {bits}", font_size=32, color=WHITE).to_corner(DL).shift(2*LEFT+1*DOWN)
            for i, node in enumerate(output_nodes):
                if i != idx:
                    self.play(
                        node.animate.set_color(WHITE),
                        output_labels[i].animate.set_color(WHITE),
                        output_lines[i].animate.set_color(WHITE).set_stroke(width=5),
                        run_time=0.1
                    )
            self.play(
                Transform(control_text, new_text),
                FadeIn(highlights[idx], remover=True),
                output_nodes[idx].animate.scale(1.25).set_color(active_color),
                output_labels[idx].animate.scale(1.15),
                output_lines[idx].animate.set_color(active_color).set_stroke(width=8),
                demux.animate.set_fill(GRAY_D),
                input_line.animate.set_stroke(width=9),
                input_dot.animate.scale(1.2),
                run_time=1.2
            )

            self.wait(0.7)

            self.play(
                output_nodes[idx].animate.scale(1/1.25),
                output_labels[idx].animate.scale(1/1.15),
                output_lines[idx].animate.set_stroke(width=5),
                demux.animate.set_fill(GRAY_E),
                input_line.animate.set_stroke(width=7),
                input_dot.animate.scale(1/1.2),
                run_time=0.6
            )

        self.wait(1.5)
