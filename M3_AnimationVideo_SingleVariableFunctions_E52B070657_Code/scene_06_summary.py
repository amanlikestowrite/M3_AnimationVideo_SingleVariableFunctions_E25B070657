"""
scene_06_summary.py — Scene 6: Summary & Credits.

Recaps the 3 core takeaways on screen, then presents the Closing Frame with
references, programmatic music credit, student metadata, and AI disclosure.
"""

from manim import (
    DOWN,
    FadeIn,
    FadeOut,
    LEFT,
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
    CONCEPT_TITLE,
    COURSE_NAME,
    PANEL_BG,
    PANEL_BORDER,
    STUDENT_ID,
    STUDENT_NAME,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TTS_ENGINE,
)
from helpers import (
    apply_scene_defaults,
    load_beat_timings,
    make_scene_header,
    make_text,
    sync_wait,
)


class Scene06Summary(Scene):
    def construct(self) -> None:
        apply_scene_defaults()
        beats = load_beat_timings("scene_06", [(17.0, 1.5), (12.0, 1.8)])

        header = make_scene_header("Scene 6 • Summary & Credits", "Three Key Takeaways")
        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.6)

        # === Beat 1: 3 Core Takeaways ===
        d1, p1 = beats[0]
        takeaways = [
            ("1. Unique Output", "A function assigns each input x in its domain to EXACTLY ONE output f(x).", COLOR_INPUT),
            ("2. Visual Rule", "Its graph is the set of all points (x, f(x)), passing the vertical line test.", COLOR_GRAPH),
            ("3. Complete Story", "Intercepts, vertex, symmetry, domain, range & monotonicity all live on the graph.", COLOR_HIGHLIGHT),
        ]

        cards = VGroup()
        for title_s, body_s, col in takeaways:
            card = RoundedRectangle(
                corner_radius=0.18,
                width=11.4,
                height=1.35,
                fill_color=PANEL_BG,
                fill_opacity=0.95,
                stroke_color=col,
                stroke_width=2.5,
            )
            t_txt = make_text(title_s, font_size=22, color=col, weight="BOLD")
            b_txt = make_text(body_s, font_size=21, color=TEXT_PRIMARY)
            inner = VGroup(t_txt, b_txt).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(card.get_center())
            inner.align_to(card, LEFT).shift([0.35, 0, 0])
            cards.add(VGroup(card, inner))

        cards.arrange(DOWN, buff=0.28).move_to([0, -0.35, 0])
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=1.8)

        sync_wait(self, d1 + p1, 0.6 + 3 * 1.8)

        # === Beat 2: Closing Frame (References, Music Credit, AI Disclosure) ===
        d2, p2 = beats[1]
        self.play(FadeOut(VGroup(header, cards)), run_time=0.6)

        closing_box = RoundedRectangle(
            corner_radius=0.22,
            width=12.0,
            height=6.2,
            fill_color=PANEL_BG,
            fill_opacity=0.96,
            stroke_color=PANEL_BORDER,
            stroke_width=2.5,
        ).move_to([0, 0, 0])

        c_title = make_text(f"{COURSE_NAME}  •  {CONCEPT_TITLE}", font_size=26, color=COLOR_GRAPH, weight="BOLD")
        c_student = make_text(f"Created by {STUDENT_NAME}  (URN: {STUDENT_ID})", font_size=22, color=COLOR_INPUT)

        ref_hdr = make_text("REFERENCES", font_size=17, color=COLOR_HIGHLIGHT, weight="BOLD")
        ref_l1 = make_text("• Manim Community Edition Documentation (docs.manim.community)", font_size=19, color=TEXT_PRIMARY)
        ref_l2 = make_text("• Course Textbook: Linear Algebra and Calculus (M3) [Course Reader Placeholder]", font_size=19, color=TEXT_PRIMARY)

        mus_hdr = make_text("MUSIC & AUDIO CREDIT", font_size=17, color=COLOR_OUTPUT, weight="BOLD")
        mus_l1 = make_text("• Ambient background pad: synthesized programmatically with NumPy (−25 dB)", font_size=19, color=TEXT_PRIMARY)

        ai_hdr = make_text("AI ASSISTANCE DISCLOSURE", font_size=17, color=COLOR_INPUT, weight="BOLD")
        ai_l1 = make_text(
            "Script, narration text and Manim code were generated with AI assistance (Google Antigravity);",
            font_size=18,
            color=TEXT_MUTED,
        )
        ai_l2 = make_text(
            f"TTS voice by {TTS_ENGINE}; all mathematics verified with SymPy and by hand.",
            font_size=18,
            color=TEXT_MUTED,
        )

        closing_content = VGroup(
            c_title,
            c_student,
            ref_hdr,
            ref_l1,
            ref_l2,
            mus_hdr,
            mus_l1,
            ai_hdr,
            ai_l1,
            ai_l2,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        closing_content.move_to(closing_box.get_center())

        self.play(FadeIn(closing_box), Write(closing_content), run_time=3.2)
        sync_wait(self, d2 + p2, 3.8)
        self.play(FadeOut(VGroup(closing_box, closing_content)), run_time=0.6)
