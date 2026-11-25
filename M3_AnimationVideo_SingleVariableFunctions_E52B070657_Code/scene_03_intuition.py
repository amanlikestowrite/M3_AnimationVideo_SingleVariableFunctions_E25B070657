"""
scene_03_intuition.py — Scene 3: Visual Intuition.

Builds the graph of f(x) = x² − 4x + 3 from scratch:
1. Draw labelled axes (x blue, f(x) orange) and empty input-output table.
2. Plot each table point one at a time by sliding from x-axis to (x, f(x)).
3. Connect into a smooth yellow parabola with a live x / f(x) tracker.
4. Sweep a vertical line across the curve to verify the vertical line test.
"""

from manim import (
    Create,
    DashedLine,
    Dot,
    DOWN,
    FadeIn,
    FadeOut,
    Flash,
    LEFT,
    Line,
    RIGHT,
    RoundedRectangle,
    Scene,
    UP,
    VGroup,
    ValueTracker,
    Write,
    always_redraw,
)

from config import (
    COLOR_GRAPH,
    COLOR_HIGHLIGHT,
    COLOR_INPUT,
    COLOR_OUTPUT,
    PANEL_BG,
    PANEL_BORDER,
    TEXT_MUTED,
    TEXT_PRIMARY,
    WORKED_TABLE,
    worked_func,
)
from helpers import (
    apply_scene_defaults,
    build_coordinate_axes,
    load_beat_timings,
    make_math_text,
    make_scene_header,
    make_text,
    sync_wait,
)


class Scene03Intuition(Scene):
    def construct(self) -> None:
        apply_scene_defaults()
        beats = load_beat_timings("scene_03", [(10.0, 1.0), (18.0, 1.2), (14.0, 1.0), (10.0, 1.0)])

        header = make_scene_header("Scene 3 • Visual Intuition", "Building the Graph: f(x) = x² − 4x + 3")
        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.6)

        # === Beat 1: Draw Coordinate Axes & Table Frame ===
        d1, p1 = beats[0]
        axes, axis_labels = build_coordinate_axes(x_range=(-2, 6, 1), y_range=(-2, 9, 1), x_length=7.0, y_length=5.2)
        axes_group = VGroup(axes, axis_labels).move_to([2.2, -0.35, 0])

        table_box = RoundedRectangle(
            corner_radius=0.16,
            width=3.6,
            height=5.0,
            fill_color=PANEL_BG,
            fill_opacity=0.94,
            stroke_color=PANEL_BORDER,
            stroke_width=2,
        ).move_to([-4.6, -0.35, 0])

        tbl_hdr = VGroup(
            make_math_text("x", font_size=24, color=COLOR_INPUT),
            make_math_text("f(x)", font_size=24, color=COLOR_OUTPUT),
        ).arrange(RIGHT, buff=1.1).move_to(table_box.get_top() + DOWN * 0.42)
        tbl_line = Line(
            table_box.get_left() + RIGHT * 0.25 + UP * 1.85,
            table_box.get_right() + LEFT * 0.25 + UP * 1.85,
            color=PANEL_BORDER,
            stroke_width=1.5,
        )

        self.play(Create(axes), FadeIn(axis_labels), run_time=2.2)
        self.play(FadeIn(table_box), FadeIn(tbl_hdr), Create(tbl_line), run_time=1.2)
        sync_wait(self, d1 + p1, 4.0)

        # === Beat 2: Plot Table Points One by One ===
        d2, p2 = beats[1]
        plotted_dots = VGroup()
        table_rows = VGroup()
        per_point_time = max(1.6, (d2 + p2 - 1.0) / len(WORKED_TABLE))

        for idx, (xi, yi) in enumerate(WORKED_TABLE):
            row_y = table_box.get_top()[1] - 1.0 - idx * 0.56
            x_cell = make_math_text(str(xi), font_size=22, color=COLOR_INPUT).move_to([tbl_hdr[0].get_x(), row_y, 0])
            y_cell = make_math_text(str(yi), font_size=22, color=COLOR_OUTPUT).move_to([tbl_hdr[1].get_x(), row_y, 0])
            row = VGroup(x_cell, y_cell)
            table_rows.add(row)

            x_dot = Dot(axes.c2p(xi, 0), color=COLOR_INPUT, radius=0.07)
            guide = DashedLine(axes.c2p(xi, 0), axes.c2p(xi, yi), color=TEXT_MUTED, stroke_width=1.8)
            pt_dot = Dot(axes.c2p(xi, yi), color=COLOR_GRAPH, radius=0.09)
            plotted_dots.add(pt_dot)

            self.play(FadeIn(row), FadeIn(x_dot), run_time=0.35)
            self.play(Create(guide), FadeIn(pt_dot), run_time=0.55)
            self.play(Flash(pt_dot, color=COLOR_HIGHLIGHT, flash_radius=0.25), FadeOut(x_dot), FadeOut(guide), run_time=0.45)
            sync_wait(self, per_point_time, 1.35)

        # === Beat 3: Smooth Parabola + Live ValueTracker Readout ===
        d3, p3 = beats[2]
        curve = axes.plot(worked_func, x_range=[-1.15, 5.15], color=COLOR_GRAPH, stroke_width=4)
        self.play(Create(curve), run_time=2.5)

        tracker = ValueTracker(-1.0)
        moving_dot = always_redraw(
            lambda: Dot(axes.c2p(tracker.get_value(), worked_func(tracker.get_value())), color=COLOR_HIGHLIGHT, radius=0.11)
        )
        v_proj = always_redraw(
            lambda: DashedLine(
                axes.c2p(tracker.get_value(), 0),
                axes.c2p(tracker.get_value(), worked_func(tracker.get_value())),
                color=COLOR_INPUT,
                stroke_width=2,
            )
        )
        h_proj = always_redraw(
            lambda: DashedLine(
                axes.c2p(0, worked_func(tracker.get_value())),
                axes.c2p(tracker.get_value(), worked_func(tracker.get_value())),
                color=COLOR_OUTPUT,
                stroke_width=2,
            )
        )
        readout_box = RoundedRectangle(
            corner_radius=0.14,
            width=3.6,
            height=1.15,
            fill_color=PANEL_BG,
            fill_opacity=0.95,
            stroke_color=COLOR_HIGHLIGHT,
            stroke_width=2,
        ).move_to([-4.6, -3.25, 0])
        readout_text = always_redraw(
            lambda: VGroup(
                make_math_text(f"x = {tracker.get_value():.2f}", font_size=22, color=COLOR_INPUT),
                make_math_text(f"f(x) = {worked_func(tracker.get_value()):.2f}", font_size=22, color=COLOR_OUTPUT),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            .move_to(readout_box.get_center())
        )

        self.play(FadeIn(readout_box), FadeIn(readout_text), FadeIn(moving_dot), Create(v_proj), Create(h_proj), run_time=0.8)
        self.play(tracker.animate.set_value(5.0), run_time=6.5)
        sync_wait(self, d3 + p3, 9.8)

        # === Beat 4: Vertical Line Test Sweep ===
        d4, p4 = beats[3]
        self.play(FadeOut(VGroup(moving_dot, v_proj, h_proj, readout_box, readout_text)), run_time=0.5)

        sweep_x = ValueTracker(-1.1)
        v_line = always_redraw(
            lambda: Line(
                axes.c2p(sweep_x.get_value(), -1.8),
                axes.c2p(sweep_x.get_value(), 8.8),
                color=COLOR_HIGHLIGHT,
                stroke_width=3,
            )
        )
        hit_dot = always_redraw(
            lambda: Dot(axes.c2p(sweep_x.get_value(), worked_func(sweep_x.get_value())), color=COLOR_HIGHLIGHT, radius=0.11)
        )
        vlt_badge = make_text("Vertical Line Test: 1 intersection ✓", font_size=22, color=COLOR_HIGHLIGHT, weight="BOLD")
        vlt_badge.next_to(table_box, DOWN, buff=0.28)

        self.play(Create(v_line), FadeIn(hit_dot), Write(vlt_badge), run_time=0.8)
        self.play(sweep_x.animate.set_value(5.1), run_time=5.0)
        sync_wait(self, d4 + p4, 6.3)

        self.play(FadeOut(VGroup(header, axes_group, table_box, tbl_hdr, tbl_line, table_rows, plotted_dots, curve, v_line, hit_dot, vlt_badge)), run_time=0.6)
