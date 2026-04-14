from manim import *

class Tube(MovingCameraScene):
    def construct(self):
        self.play(self.camera.frame.animate.set(width=20))
        # Sliders for tube length and width
        length_track = ValueTracker(5.0)
        width_track  = ValueTracker(1.0)

        # Tube (left side)
        def get_tube():
            L = length_track.get_value()
            W = width_track.get_value()
            tube = Polygon(
                [-L/2, +W/2, 0],
                [ L/2, +W/2, 0],
                [ L/2, -W/2, 0],
                [-L/2, -W/2, 0],
                color=BLUE,
                fill_opacity=0.1,
                stroke_width=3
            ).shift(LEFT*7)
            return tube

        tube = always_redraw(get_tube)

        # Axes for transmitted data vs time (right side)
        axes = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 10, 2],
            x_length=4.0,
            y_length=3.0,
            axis_config={"include_tip": False, "numbers_to_exclude": []}
        ).to_edge(UR, buff=0.5)

        # Latency = proportional to length (signal travel time)
        # Data rate   = proportional to width (capacity)
        def get_latency():
            return 0.5 * length_track.get_value()

        def get_data_rate():
            return 2.0 * width_track.get_value()

        # Curve: transmitted_data(t) = min( data_rate * t, data_rate * (t - latency) after latency )
        # For simplicity, assume we start sending at t=0, first bit arrives at t=latency
        def get_curve():
            L = get_latency()
            R = get_data_rate()
            num_samples = 100
            points = []
            for i in range(num_samples + 1):
                t = 6.0 * i / num_samples
                if t <= L:
                    # No data has arrived yet
                    y = 0.0
                else:
                    # Data has arrived; total received = R * (t - L)
                    y = min(R * (t - L), 10.0)  # cap at plot max
                points.append(axes.coords_to_point(t, y))
            return VMobject().set_points_as_corners(points).set_color(GREEN)

        curve = always_redraw(get_curve)

        # Labels
        tube_label = always_redraw(
            lambda: Text("Bus", font_size=24).next_to(tube, UP)
        )
        plot_label = Text("Data vs Time", font_size=24).next_to(axes, UP)

        # Sliders as DecimalNumber below tube
        length_label = Text("Length:", font_size=18).next_to(tube, DOWN, buff=0.1).shift(DOWN*2)
        length_val = always_redraw(
            lambda: DecimalNumber(length_track.get_value(), num_decimal_places=1)
            .next_to(length_label, RIGHT, buff=0.2)
        )

        width_label = Text("Width:", font_size=18).next_to(length_label, DOWN, buff=0.2)
        width_val = always_redraw(
            lambda: DecimalNumber(width_track.get_value(), num_decimal_places=1)
            .next_to(width_label, RIGHT, buff=0.2)
        )

        # Bring everything together
        self.add(
            tube, tube_label,
            axes, axes.get_axis_labels(r"t", r"Q(t)"),
            curve, plot_label,
            length_label, length_val,
            width_label, width_val,
        )

        # Interactively vary length and width
        self.play(
            length_track.animate.set_value(3.0),
            width_track.animate.set_value(2.0),
            run_time=3.0,
            rate_func=linear
        )

        self.play(
            length_track.animate.set_value(7.0),
            width_track.animate.set_value(0.5),
            run_time=3.0,
            rate_func=linear
        )

        self.wait()
