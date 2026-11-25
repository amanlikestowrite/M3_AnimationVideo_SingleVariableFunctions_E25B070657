"""
scene_04_worked_example.py — Scene 4: Worked Example.

Step-by-step algebraic derivation on f(x) = x² − 4x + 3 paired with live
geometric updates on the graph:
1. Factor to find roots (x = 1, 3)
2. Compute f(0) = 3 for y-intercept
3. Complete the square to (x − 2)² − 1 for vertex (2, −1)
4. Show symmetry about x = 2 with f(2 − t) = f(2 + t) and mirrored pairs
5. State Domain (−∞, ∞) and Range [−1, ∞)
"""

from manim import (
    Create,
    DashedLine,
    Dot,
    DoubleArrow,
    DOWN,
    FadeIn,
    FadeOut,
    LEFT,
    RIGHT,
    RoundedRectangle,
    Scene,
    UP,
    VGroup,
    Write,
)

from config import (
    COLOR_GRAPH,
    COLOR_HIGHLIGHT,
    COLOR_INPUT,
    COLOR_OUTPUT,
    COLOR_SYMMETRY,
    PANEL_BG,
    PANEL_BORDER,
    TEXT_MUTED,
    TEXT_PRIMARY,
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


class Scene04WorkedExample(Scene):
    def construct(self) -> None:
        apply_scene_defaults()
        beats = load_beat_timings(
            "scene_04",
            [(15.0, 1.5), (12.0, 1.3), (19.0, 1.5), (16.0, 1.5), (13.0, 1.5)],
        )

        header = make_scene_header("Scene 4 • Worked Example", "Algebraic Features of f(x) = x² − 4x + 3")

        # Right-side graph panel
        axes, axis_labels = build_coordinate_axes(x_range=(-2, 6, 1), y_range=(-2, 9, 1), x_length=6.0, y_length=5.0)
        axes_group = VGroup(axes, axis_labels).move_to([3.3, -0.4, 0])
        curve = axes.plot(worked_func, x_range=[-1.1, 5.1], color=COLOR_GRAPH, stroke_width=3.5)

        # Left-side algebra card
        alg_box = RoundedRectangle(
            corner_radius=0.18,
            width=6.0,
            height=5.2,
            fill_color=PANEL_BG,
            fill_opacity=0.94,
            stroke_color=PANEL_BORDER,
            stroke_width=2,
        ).move_to([-3.3, -0.4, 0])

        self.play(FadeIn(header, shift=DOWN * 0.15), FadeIn(alg_box), Create(axes), FadeIn(axis_labels), Create(curve), run_time=1.8)

        # === Beat 1: Factor & Roots ===
        d1, p1 = beats[0]
        s1_t = make_text("1. Roots (x-intercepts)", font_size=22, color=COLOR_HIGHLIGHT, weight="BOLD")
        s1_l1 = make_math_text("f(x) = x² − 4x + 3", font_size=24, color=TEXT_PRIMARY)
        s1_l2 = make_math_text("     = (x − 1)(x − 3)", font_size=24, color=COLOR_GRAPH)
        s1_l3 = make_math_text("f(x) = 0  ⇒  x = 1,  x = 3", font_size=23, color=COLOR_HIGHLIGHT)
        b1_alg = VGroup(s1_t, s1_l1, s1_l2, s1_l3).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        b1_alg.move_to(alg_box.get_top() + DOWN * 1.35 + LEFT * 0.2)

        r1_dot = Dot(axes.c2p(1, 0), color=COLOR_HIGHLIGHT, radius=0.1)
        r2_dot = Dot(axes.c2p(3, 0), color=COLOR_HIGHLIGHT, radius=0.1)
        r1_lbl = make_math_text("(1, 0)", font_size=18, color=COLOR_HIGHLIGHT).next_to(r1_dot, UP + LEFT, buff=0.1)
        r2_lbl = make_math_text("(3, 0)", font_size=18, color=COLOR_HIGHLIGHT).next_to(r2_dot, UP + RIGHT, buff=0.1)

        self.play(Write(s1_t), Write(s1_l1), run_time=1.4)
        self.play(Write(s1_l2), run_time=1.4)
        self.play(Write(s1_l3), FadeIn(r1_dot), FadeIn(r2_dot), FadeIn(r1_lbl), FadeIn(r2_lbl), run_time=1.6)
        sync_wait(self, d1 + p1, 6.2)

        # === Beat 2: y-intercept ===
        d2, p2 = beats[1]
        s2_t = make_text("2. y-intercept (set x = 0)", font_size=22, color=COLOR_OUTPUT, weight="BOLD")
        s2_l1 = make_math_text("f(0) = 0² − 4(0) + 3 = 3", font_size=23, color=TEXT_PRIMARY)
        s2_l2 = make_math_text("Point: (0, 3)", font_size=23, color=COLOR_OUTPUT)
        b2_alg = VGroup(s2_t, s2_l1, s2_l2).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        b2_alg.next_to(b1_alg, DOWN, aligned_edge=LEFT, buff=0.45)

        y_dot = Dot(axes.c2p(0, 3), color=COLOR_OUTPUT, radius=0.1)
        y_lbl = make_math_text("(0, 3)", font_size=18, color=COLOR_OUTPUT).next_to(y_dot, UP + RIGHT, buff=0.12)

        self.play(Write(s2_t), Write(s2_l1), run_time=1.6)
        self.play(Write(s2_l2), FadeIn(y_dot), FadeIn(y_lbl), run_time=1.4)
        sync_wait(self, d2 + p2, 3.0)

        # === Beat 3: Complete the Square & Vertex ===
        d3, p3 = beats[2]
        self.play(FadeOut(VGroup(b1_alg, b2_alg)), run_time=0.5)

        s3_t = make_text("3. Complete the Square → Vertex", font_size=22, color=COLOR_GRAPH, weight="BOLD")
        s3_l1 = make_math_text("f(x) = (x² − 4x) + 3", font_size=23, color=TEXT_PRIMARY)
        s3_l2 = make_math_text("     = (x² − 4x + 4) − 4 + 3", font_size=23, color=COLOR_HIGHLIGHT)
        s3_l3 = make_math_text("     = (x − 2)² − 1", font_size=25, color=COLOR_GRAPH)
        s3_l4 = make_math_text("Since (x − 2)² ≥ 0:", font_size=21, color=TEXT_MUTED)
        s3_l5 = make_math_text("Minimum = −1 at x = 2  ⇒  (2, −1)", font_size=22, color=COLOR_HIGHLIGHT)
        b3_alg = VGroup(s3_t, s3_l1, s3_l2, s3_l3, s3_l4, s3_l5).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        b3_alg.move_to(alg_box.get_center() + UP * 0.25)

        v_dot = Dot(axes.c2p(2, -1), color=COLOR_HIGHLIGHT, radius=0.11)
        v_lbl = make_math_text("Vertex (2, −1)", font_size=18, color=COLOR_HIGHLIGHT).next_to(v_dot, DOWN, buff=0.14)

        self.play(Write(s3_t), Write(s3_l1), run_time=1.6)
        self.play(Write(s3_l2), run_time=1.8)
        self.play(Write(s3_l3), run_time=1.6)
        self.play(Write(s3_l4), Write(s3_l5), FadeIn(v_dot), FadeIn(v_lbl), run_time=2.0)
        sync_wait(self, d3 + p3, 7.5)

        # === Beat 4: Axis of Symmetry x = 2 ===
        d4, p4 = beats[3]
        self.play(FadeOut(b3_alg), run_time=0.5)

        s4_t = make_text("4. Symmetry about x = 2", font_size=22, color=COLOR_SYMMETRY, weight="BOLD")
        s4_l1 = make_math_text("f(2 − t) = ((2 − t) − 2)² − 1 = t² − 1", font_size=21, color=TEXT_PRIMARY)
        s4_l2 = make_math_text("f(2 + t) = ((2 + t) − 2)² − 1 = t² − 1", font_size=21, color=COLOR_PRIMARY if False else COLOR_SYMMETRY)
        s4_l3 = make_math_text("Pair 1: f(1) = f(3) = 0", font_size=22, color=COLOR_HIGHLIGHT)
        s4_l4 = make_math_text("Pair 2: f(0) = f(4) = 3", font_size=22, color=COLOR_OUTPUT)
        b4_alg = VGroup(s4_t, s4_l1, s4_l2, s4_l3, s4_l4).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        b4_alg.move_to(alg_box.get_center() + UP * 0.2)

        sym_line = DashedLine(axes.c2p(2, -1.8), axes.c2p(2, 8.6), color=COLOR_SYMMETRY, stroke_width=3)
        sym_lbl = make_math_text("x = 2", font_size=19, color=COLOR_SYMMETRY).next_to(sym_line, UP, buff=0.08)
        p4_dot = Dot(axes.c2p(4, 3), color=COLOR_OUTPUT, radius=0.1)
        p4_lbl = make_math_text("(4, 3)", font_size=18, color=COLOR_OUTPUT).next_to(p4_dot, RIGHT, buff=0.1)
        mirror_arrow = DoubleArrow(axes.c2p(0.15, 3), axes.c2p(3.85, 3), color=COLOR_SYMMETRY, stroke_width=2.5, buff=0)

        self.play(Create(sym_line), FadeIn(sym_lbl), Write(s4_t), run_time=1.4)
        self.play(Write(s4_l1), Write(s4_l2), run_time=2.2)
        self.play(Write(s4_l3), Write(s4_l4), FadeIn(p4_dot), FadeIn(p4_lbl), Create(mirror_arrow), run_time=2.0)
        sync_wait(self, d4 + p4, 6.1)

        # === Beat 5: Domain & Range ===
        d5, p5 = beats[4]
        self.play(FadeOut(b4_alg), run_time=0.4)

        s5_t = make_text("5. Domain & Range", font_size=22, color=COLOR_INPUT, weight="BOLD")
        s5_l1 = make_math_text("Domain: (−∞, ∞)", font_size=25, color=COLOR_INPUT)
        s5_l2 = make_text("Every real x can be squared.", font_size=20, color=TEXT_MUTED)
        s5_l3 = make_math_text("Range: [−1, ∞)", font_size=25, color=COLOR_OUTPUT)
        s5_l4 = make_text("Outputs never drop below −1.", font_size=20, color=TEXT_MUTED)
        b5_alg = VGroup(s5_t, s5_l1, s5_l2, s5_l3, s5_l4).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        b5_alg.move_to(alg_box.get_center() + UP * 0.2)

        self.play(Write(s5_t), Write(s5_l1), Write(s5_l2), run_time=2.0)
        self.play(Write(s5_l3), Write(s5_l4), run_time=2.0)
        sync_wait(self, d5 + p5, 4.4)

        self.play(
            FadeOut(
                VGroup(
                    header,
                    alg_box,
                    b5_alg,
                    axes_group,
                    curve,
                    r1_dot,
                    r2_dot,
                    r1_lbl,
                    r2_lbl,
                    y_dot,
                    y_lbl,
                    v_dot,
                    v_lbl,
                    sym_line,
                    sym_lbl,
                    p4_dot,
                    p4_lbl,
                    mirror_arrow,
                )
            ),
            run_time=0.6,
        )
