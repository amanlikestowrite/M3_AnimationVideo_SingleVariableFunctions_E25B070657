"""
scene_02_concept.py — Scene 2: Concept Introduction.

States the formal definition of a single-variable function, defines all key
notation (x, f(x), domain, range, graph), and displays the learning objective.
"""

from manim import (
    Arrow,
    Create,
    DOWN,
    Ellipse,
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
    LEARNING_OBJECTIVE,
    PANEL_BG,
    PANEL_BORDER,
    TEXT_MUTED,
    TEXT_PRIMARY,
)
from helpers import (
    apply_scene_defaults,
    load_beat_timings,
    make_math_text,
    make_scene_header,
    make_text,
    sync_wait,
)


class Scene02Concept(Scene):
    def construct(self) -> None:
        apply_scene_defaults()
        beats = load_beat_timings("scene_02", [(11.0, 1.0), (12.0, 1.0), (11.0, 1.2)])

        header = make_scene_header("Scene 2 • Concept Introduction", "Definition, Notation & Goal")
        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.6)

        # === Beat 1: Formal Definition + Input-Output Mapping Diagram ===
        d1, p1 = beats[0]
        def_box = RoundedRectangle(
            corner_radius=0.18,
            width=6.8,
            height=2.6,
            fill_color=PANEL_BG,
            fill_opacity=0.95,
            stroke_color=COLOR_HIGHLIGHT,
            stroke_width=2.5,
        ).move_to([-2.9, 1.0, 0])

        def_title = make_text("FORMAL DEFINITION", font_size=18, color=COLOR_HIGHLIGHT, weight="BOLD")
        def_l1 = make_text("A function f assigns each input x", font_size=24, color=TEXT_PRIMARY)
        def_l2 = make_text("in the domain to EXACTLY ONE", font_size=24, color=COLOR_GRAPH, weight="BOLD")
        def_l3 = make_text("output f(x).", font_size=24, color=COLOR_OUTPUT, weight="BOLD")
        def_text = VGroup(def_title, def_l1, def_l2, def_l3).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        def_text.move_to(def_box.get_center())

        # Mapping ovals on the right
        dom_oval = Ellipse(width=1.7, height=3.0, color=COLOR_INPUT, stroke_width=2.5).move_to([2.3, 0.9, 0])
        rng_oval = Ellipse(width=1.7, height=3.0, color=COLOR_OUTPUT, stroke_width=2.5).move_to([5.1, 0.9, 0])
        dom_lbl = make_text("Domain", font_size=18, color=COLOR_INPUT, weight="BOLD").next_to(dom_oval, UP, buff=0.12)
        rng_lbl = make_text("Range", font_size=18, color=COLOR_OUTPUT, weight="BOLD").next_to(rng_oval, UP, buff=0.12)

        in_nums = VGroup(
            make_math_text("1", font_size=24, color=COLOR_INPUT),
            make_math_text("2", font_size=24, color=COLOR_INPUT),
            make_math_text("3", font_size=24, color=COLOR_INPUT),
        ).arrange(DOWN, buff=0.45).move_to(dom_oval.get_center())

        out_nums = VGroup(
            make_math_text("0", font_size=24, color=COLOR_OUTPUT),
            make_math_text("−1", font_size=24, color=COLOR_OUTPUT),
        ).arrange(DOWN, buff=0.75).move_to(rng_oval.get_center())

        arrows = VGroup(
            Arrow(in_nums[0].get_right(), out_nums[0].get_left(), buff=0.15, color=COLOR_HIGHLIGHT, stroke_width=3),
            Arrow(in_nums[1].get_right(), out_nums[1].get_left(), buff=0.15, color=COLOR_HIGHLIGHT, stroke_width=3),
            Arrow(in_nums[2].get_right(), out_nums[0].get_left(), buff=0.15, color=COLOR_HIGHLIGHT, stroke_width=3),
        )
        valid_tag = make_text("1 arrow per input ✓", font_size=18, color=COLOR_HIGHLIGHT, weight="BOLD").next_to(
            VGroup(dom_oval, rng_oval), DOWN, buff=0.18
        )

        self.play(FadeIn(def_box), Write(def_text), run_time=2.2)
        self.play(Create(dom_oval), Create(rng_oval), FadeIn(dom_lbl), FadeIn(rng_lbl), run_time=1.4)
        self.play(FadeIn(in_nums), FadeIn(out_nums), run_time=1.0)
        self.play(Create(arrows), FadeIn(valid_tag), run_time=1.6)
        sync_wait(self, d1 + p1, 6.8)

        # === Beat 2: Notation Legend ===
        d2, p2 = beats[1]
        self.play(
            FadeOut(VGroup(def_box, def_text, dom_oval, rng_oval, dom_lbl, rng_lbl, in_nums, out_nums, arrows, valid_tag)),
            run_time=0.6,
        )

        notation_items = [
            ("x", COLOR_INPUT, "Input variable (independent value on horizontal axis)"),
            ("f(x)", COLOR_OUTPUT, "Output value assigned to x (vertical axis)"),
            ("Domain", COLOR_INPUT, "Set of all allowed inputs x"),
            ("Range", COLOR_OUTPUT, "Set of all outputs f(x) actually produced"),
            ("Graph", COLOR_GRAPH, "Set of all ordered pairs (x, f(x)) in the plane"),
        ]

        rows = VGroup()
        for sym, col, desc in notation_items:
            sym_m = make_math_text(sym, font_size=26, color=col)
            sym_m.set_width(min(sym_m.width, 1.8))
            sep = make_text("→", font_size=24, color=TEXT_MUTED)
            desc_m = make_text(desc, font_size=23, color=TEXT_PRIMARY)
            row = VGroup(sym_m, sep, desc_m).arrange(RIGHT, buff=0.35)
            rows.add(row)

        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.3, 0])
        for row in rows:
            self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=1.1)

        sync_wait(self, d2 + p2, 0.6 + 5 * 1.1)

        # === Beat 3: Learning Objective on Screen ===
        d3, p3 = beats[2]
        self.play(FadeOut(rows), run_time=0.5)

        obj_card = RoundedRectangle(
            corner_radius=0.22,
            width=11.6,
            height=3.6,
            fill_color=PANEL_BG,
            fill_opacity=0.96,
            stroke_color=COLOR_GRAPH,
            stroke_width=3,
        ).move_to([0, -0.2, 0])

        obj_tag = make_text("LEARNING OBJECTIVE", font_size=20, color=COLOR_GRAPH, weight="BOLD")
        # Wrap the exact required learning objective sentence cleanly
        obj_lines = VGroup(
            make_text("“By the end of this video, the viewer will be able to explain", font_size=24, color=TEXT_PRIMARY),
            make_text("how a function maps inputs to outputs, and read its graph", font_size=24, color=TEXT_PRIMARY),
            make_text("to find domain, range, intercepts, vertex, symmetry,", font_size=24, color=COLOR_HIGHLIGHT, weight="BOLD"),
            make_text("and increasing/decreasing behaviour.”", font_size=24, color=COLOR_HIGHLIGHT, weight="BOLD"),
        ).arrange(DOWN, buff=0.18)

        obj_group = VGroup(obj_tag, obj_lines).arrange(DOWN, buff=0.32).move_to(obj_card.get_center())
        # Keep LEARNING_OBJECTIVE referenced cleanly for auditability
        assert "domain, range" in LEARNING_OBJECTIVE

        self.play(FadeIn(obj_card), FadeIn(obj_tag), run_time=1.0)
        self.play(Write(obj_lines), run_time=3.2)
        sync_wait(self, d3 + p3, 4.7)
        self.play(FadeOut(VGroup(header, obj_card, obj_group)), run_time=0.6)
