"""
scene_05_interpretation.py — Scene 5: Geometric Interpretation.

Connects the algebraic findings back to the graph:
1. Shade decreasing (−∞, 2) vs increasing (2, ∞) branches and mark the minimum.
2. Highlight Domain (−∞, ∞) on the x-axis and Range [−1, ∞) on the y-axis.
3. Answer the Scene 1 guiding question.
"""

from manim import (
    Arrow,
    Create,
    DashedLine,
    Dot,
    DOWN,
    FadeIn,
    FadeOut,
    LEFT,
    Line,
    RIGHT,
    RoundedRectangle,
    Scene,
    UP,
    VGroup,
    Write,
)

from config import (
    COLOR_DEC,
    COLOR_GRAPH,
    COLOR_HIGHLIGHT,
    COLOR_INC,
    COLOR_INPUT,
    COLOR_OUTPUT,
    COLOR_SYMMETRY,
    PANEL_BG,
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


class Scene05Interpretation(Scene):
    def construct(self) -> None:
        apply_scene_defaults()
        beats = load_beat_timings("scene_05", [(14.0, 1.2), (14.0, 1.2), (12.0, 1.2)])

        header = make_scene_header("Scene 5 • Interpretation", "From Algebra Back to Geometry")
        axes, axis_labels = build_coordinate_axes(x_range=(-2, 6, 1), y_range=(-2, 9, 1), x_length=6.6, y_length=5.1)
        axes_group = VGroup(axes, axis_labels).move_to([2.6, -0.35, 0])

        sym_line = DashedLine(axes.c2p(2, -1.8), axes.c2p(2, 8.6), color=COLOR_SYMMETRY, stroke_width=2.5)
        v_dot = Dot(axes.c2p(2, -1), color=COLOR_HIGHLIGHT, radius=0.11)
        v_lbl = make_math_text("Min (2, −1)", font_size=18, color=COLOR_HIGHLIGHT).next_to(v_dot, DOWN, buff=0.12)

        self.play(FadeIn(header, shift=DOWN * 0.15), Create(axes), FadeIn(axis_labels), Create(sym_line), run_time=1.2)

        # === Beat 1: Decreasing vs Increasing Regions ===
        d1, p1 = beats[0]
        dec_curve = axes.plot(worked_func, x_range=[-1.1, 2.0], color=COLOR_DEC, stroke_width=5)
        inc_curve = axes.plot(worked_func, x_range=[2.0, 5.1], color=COLOR_INC, stroke_width=5)

        dec_card = RoundedRectangle(
            corner_radius=0.16,
            width=4.8,
            height=1.45,
            fill_color=PANEL_BG,
            fill_opacity=0.95,
            stroke_color=COLOR_DEC,
            stroke_width=2.5,
        ).move_to([-3.6, 1.2, 0])
        dec_txt = VGroup(
            make_text("Decreasing on (−∞, 2)", font_size=22, color=COLOR_DEC, weight="BOLD"),
            make_text("As x grows, f(x) falls", font_size=19, color=TEXT_PRIMARY),
        ).arrange(DOWN, buff=0.12).move_to(dec_card.get_center())

        inc_card = RoundedRectangle(
            corner_radius=0.16,
            width=4.8,
            height=1.45,
            fill_color=PANEL_BG,
            fill_opacity=0.95,
            stroke_color=COLOR_INC,
            stroke_width=2.5,
        ).move_to([-3.6, -0.55, 0])
        inc_txt = VGroup(
            make_text("Increasing on (2, ∞)", font_size=22, color=COLOR_INC, weight="BOLD"),
            make_text("As x grows, f(x) climbs", font_size=19, color=TEXT_PRIMARY),
        ).arrange(DOWN, buff=0.12).move_to(inc_card.get_center())

        min_note = make_text("Global Min = −1 at x = 2  |  No Maximum", font_size=20, color=COLOR_GRAPH, weight="BOLD")
        min_note.move_to([-3.6, -1.75, 0])

        self.play(Create(dec_curve), FadeIn(dec_card), Write(dec_txt), run_time=2.2)
        self.play(FadeIn(v_dot), FadeIn(v_lbl), Create(inc_curve), FadeIn(inc_card), Write(inc_txt), run_time=2.4)
        self.play(Write(min_note), run_time=1.4)
        sync_wait(self, d1 + p1, 7.2)

        # === Beat 2: Domain on x-axis and Range on y-axis ===
        d2, p2 = beats[1]
        dom_bar = Arrow(axes.c2p(-1.9, 0), axes.c2p(5.9, 0), color=COLOR_INPUT, stroke_width=6, buff=0)
        dom_bar_l = Arrow(axes.c2p(5.9, 0), axes.c2p(-1.9, 0), color=COLOR_INPUT, stroke_width=6, buff=0)
        rng_bar = Arrow(axes.c2p(0, -1), axes.c2p(0, 8.8), color=COLOR_OUTPUT, stroke_width=6, buff=0)
        rng_dot = Dot(axes.c2p(0, -1), color=COLOR_OUTPUT, radius=0.1)

        dr_card = RoundedRectangle(
            corner_radius=0.16,
            width=4.8,
            height=1.55,
            fill_color=PANEL_BG,
            fill_opacity=0.95,
            stroke_color=COLOR_INPUT,
            stroke_width=2.2,
        ).move_to([-3.6, -2.95, 0])
        dr_txt = VGroup(
            make_math_text("Domain (x-axis): (−∞, ∞)", font_size=21, color=COLOR_INPUT),
            make_math_text("Range (y-axis):  [−1, ∞)", font_size=21, color=COLOR_OUTPUT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(dr_card.get_center())

        self.play(Create(dom_bar), Create(dom_bar_l), FadeIn(dr_card), Write(dr_txt[0]), run_time=2.2)
        self.play(Create(rng_bar), FadeIn(rng_dot), Write(dr_txt[1]), run_time=2.2)
        sync_wait(self, d2 + p2, 4.4)

        # === Beat 3: Answer Scene 1 Question ===
        d3, p3 = beats[2]
        answer_banner = RoundedRectangle(
            corner_radius=0.18,
            width=11.8,
            height=1.15,
            fill_color=PANEL_BG,
            fill_opacity=0.96,
            stroke_color=COLOR_HIGHLIGHT,
            stroke_width=2.5,
        ).move_to([0, 3.05, 0])
        answer_txt = make_text(
            "One rule maps each x to one f(x) — and the graph shows the whole story at a glance!",
            font_size=23,
            color=COLOR_HIGHLIGHT,
            weight="BOLD",
        ).move_to(answer_banner.get_center())

        self.play(FadeOut(header), FadeIn(answer_banner), Write(answer_txt), run_time=2.2)
        sync_wait(self, d3 + p3, 2.2)

        self.play(
            FadeOut(
                VGroup(
                    axes_group,
                    sym_line,
                    v_dot,
                    v_lbl,
                    dec_curve,
                    inc_curve,
                    dec_card,
                    dec_txt,
                    inc_card,
                    inc_txt,
                    min_note,
                    dom_bar,
                    dom_bar_l,
                    rng_bar,
                    rng_dot,
                    dr_card,
                    dr_txt,
                    answer_banner,
                    answer_txt,
                )
            ),
            run_time=0.6,
        )
