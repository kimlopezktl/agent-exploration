"""Hobonichi-inspired developer journal styling for the Digital Twin Gradio chat.

Usage with Gradio 6 (`gr.ChatInterface` or `gr.Blocks`):

    from styles import THEME, CSS, HEAD, build_header_html

    # Simple ChatInterface:
    gr.ChatInterface(
        fn=chat_fn,
        title="Kimberly Lopez",
        description="AI Digital Twin — Software Engineer II · AI & Agentic Workflows",
        examples=[
            "Who are you?",
            "Walk me through your work experience.",
            "What AI projects or certifications do you have?",
            "I'd love to connect — how can I reach you?",
        ],
    ).launch(theme=THEME, css=CSS, head=HEAD, inbrowser=True)

    # Or with the Hobonichi date-numeral header inside gr.Blocks:
    with gr.Blocks() as demo:
        gr.HTML(build_header_html())
        gr.ChatInterface(fn=chat_fn, ...)
    demo.launch(theme=THEME, css=CSS, head=HEAD, inbrowser=True)
"""

from datetime import datetime
import gradio as gr


# ---------------------------------------------------------------------------
# Design Tokens
# ---------------------------------------------------------------------------

COLORS = {
    "warm_ivory": "#FFFDF6",   # Journal background
    "parchment": "#EEE7DA",    # Application background
    "paper_white": "#FFFEF9",  # Editors and popovers
    "ink": "#352F29",          # Primary text
    "sepia": "#785D4B",        # Metadata and timestamps
    "terracotta": "#993C2D",   # Primary actions, date, selection
    "terracotta_hover": "#7F3024",
    "ink_blue": "#315871",     # Links and secondary actions
    "ink_blue_hover": "#254458",
    "sage": "#40654D",         # GitHub issues / done
    "muted_plum": "#78527B",   # Pull requests
    "sand": "#DFD6C6",         # Borders and dividers
}

STATE_COLORS = {
    "selected": {"bg": "#F5E9DA", "text": "#993C2D"},
    "todo": {"bg": "#F1EDE5", "text": "#655D52"},
    "in_progress": {"bg": "#E6EFF3", "text": "#315871"},
    "waiting": {"bg": "#F6ECD4", "text": "#805C26"},
    "done": {"bg": "#EAF0E5", "text": "#40654D"},
    "pull_request": {"bg": "#F3EBF3", "text": "#78527B"},
}

SPACING = {
    "xs": "4px",   # Icon-to-label spacing
    "sm": "8px",   # Related controls
    "md": "12px",  # Internal padding
    "lg": "16px",  # Component separation
    "xl": "24px",  # Section separation
    "xxl": "32px", # Major layout separation
}


# ---------------------------------------------------------------------------
# Google Fonts Head Tag
# ---------------------------------------------------------------------------

HEAD = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Inter:wght@400;500;600&family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,500;1,7..72,400&display=swap" rel="stylesheet">
"""


# ---------------------------------------------------------------------------
# Gradio Theme (Light-mode first, Hobonichi palette)
# ---------------------------------------------------------------------------

def _build_theme() -> gr.themes.Base:
    base = gr.themes.Base(
        font=[gr.themes.GoogleFont("Inter", weights=(400, 500, 600)), "ui-sans-serif", "system-ui", "sans-serif"],
        font_mono=[gr.themes.GoogleFont("IBM Plex Mono", weights=(400, 500)), "ui-monospace", "monospace"],
    )

    # Mirror light tokens into *_dark so OS dark mode does not override the paper theme.
    return base.set(
        # Backgrounds
        body_background_fill=COLORS["parchment"],
        body_background_fill_dark=COLORS["parchment"],
        background_fill_primary=COLORS["warm_ivory"],
        background_fill_primary_dark=COLORS["warm_ivory"],
        background_fill_secondary=COLORS["paper_white"],
        background_fill_secondary_dark=COLORS["paper_white"],

        # Typography & Text
        body_text_color=COLORS["ink"],
        body_text_color_dark=COLORS["ink"],
        body_text_color_subdued=COLORS["sepia"],
        body_text_color_subdued_dark=COLORS["sepia"],
        body_text_size="14px",
        body_text_weight="400",
        prose_text_size="14px",
        prose_text_weight="400",
        prose_header_text_weight="500",
        chatbot_text_size="14px",

        # Accents & Links
        color_accent=COLORS["terracotta"],
        color_accent_soft=STATE_COLORS["selected"]["bg"],
        color_accent_soft_dark=STATE_COLORS["selected"]["bg"],
        link_text_color=COLORS["ink_blue"],
        link_text_color_dark=COLORS["ink_blue"],
        link_text_color_hover=COLORS["ink_blue_hover"],
        link_text_color_hover_dark=COLORS["ink_blue_hover"],
        link_text_color_active=COLORS["terracotta"],
        link_text_color_active_dark=COLORS["terracotta"],
        link_text_color_visited=COLORS["muted_plum"],
        link_text_color_visited_dark=COLORS["muted_plum"],

        # Borders & Surfaces
        border_color_primary=COLORS["sand"],
        border_color_primary_dark=COLORS["sand"],
        border_color_accent=COLORS["terracotta"],
        border_color_accent_dark=COLORS["terracotta"],
        border_color_accent_subdued=COLORS["sand"],
        border_color_accent_subdued_dark=COLORS["sand"],
        code_background_fill=STATE_COLORS["todo"]["bg"],
        code_background_fill_dark=STATE_COLORS["todo"]["bg"],

        # Blocks
        block_background_fill=COLORS["warm_ivory"],
        block_background_fill_dark=COLORS["warm_ivory"],
        block_border_color=COLORS["sand"],
        block_border_color_dark=COLORS["sand"],
        block_border_width="1px",
        block_border_width_dark="1px",
        block_radius="6px",
        block_padding="12px",
        block_shadow="none",
        block_shadow_dark="none",
        block_label_background_fill=COLORS["paper_white"],
        block_label_background_fill_dark=COLORS["paper_white"],
        block_label_border_color=COLORS["sand"],
        block_label_border_color_dark=COLORS["sand"],
        block_label_text_color=COLORS["sepia"],
        block_label_text_color_dark=COLORS["sepia"],
        block_label_text_size="12px",
        block_label_text_weight="400",
        block_title_text_color=COLORS["ink"],
        block_title_text_color_dark=COLORS["ink"],
        block_info_text_color=COLORS["sepia"],
        block_info_text_color_dark=COLORS["sepia"],

        # Inputs (Editors & Popovers)
        input_background_fill=COLORS["paper_white"],
        input_background_fill_dark=COLORS["paper_white"],
        input_background_fill_focus=COLORS["paper_white"],
        input_background_fill_focus_dark=COLORS["paper_white"],
        input_background_fill_hover=COLORS["paper_white"],
        input_background_fill_hover_dark=COLORS["paper_white"],
        input_border_color=COLORS["sand"],
        input_border_color_dark=COLORS["sand"],
        input_border_color_hover=COLORS["sepia"],
        input_border_color_hover_dark=COLORS["sepia"],
        input_border_color_focus=COLORS["terracotta"],
        input_border_color_focus_dark=COLORS["terracotta"],
        input_border_width="1px",
        input_padding="12px",
        input_placeholder_color=COLORS["sepia"],
        input_placeholder_color_dark=COLORS["sepia"],
        input_radius="6px",
        input_shadow="none",
        input_shadow_focus=f"0 0 0 3px {STATE_COLORS['selected']['bg']}",
        input_text_size="14px",
        input_text_weight="400",

        # Buttons
        button_border_width="1px",
        button_medium_radius="6px",
        button_large_radius="6px",
        button_small_radius="4px",
        button_medium_text_size="13px",
        button_medium_text_weight="600",
        button_large_text_size="13px",
        button_large_text_weight="600",
        button_small_text_size="12px",
        button_small_text_weight="600",
        button_medium_padding="8px 16px",
        button_large_padding="10px 18px",
        button_small_padding="4px 10px",
        button_primary_background_fill=COLORS["terracotta"],
        button_primary_background_fill_dark=COLORS["terracotta"],
        button_primary_background_fill_hover=COLORS["terracotta_hover"],
        button_primary_background_fill_hover_dark=COLORS["terracotta_hover"],
        button_primary_border_color=COLORS["terracotta"],
        button_primary_border_color_dark=COLORS["terracotta"],
        button_primary_border_color_hover=COLORS["terracotta_hover"],
        button_primary_border_color_hover_dark=COLORS["terracotta_hover"],
        button_primary_text_color=COLORS["warm_ivory"],
        button_primary_text_color_dark=COLORS["warm_ivory"],
        button_primary_text_color_hover=COLORS["warm_ivory"],
        button_primary_text_color_hover_dark=COLORS["warm_ivory"],
        button_primary_shadow="none",
        button_primary_shadow_hover="none",
        button_primary_shadow_active="none",
        button_secondary_background_fill=COLORS["paper_white"],
        button_secondary_background_fill_dark=COLORS["paper_white"],
        button_secondary_background_fill_hover=STATE_COLORS["selected"]["bg"],
        button_secondary_background_fill_hover_dark=STATE_COLORS["selected"]["bg"],
        button_secondary_border_color=COLORS["sand"],
        button_secondary_border_color_dark=COLORS["sand"],
        button_secondary_border_color_hover=COLORS["terracotta"],
        button_secondary_border_color_hover_dark=COLORS["terracotta"],
        button_secondary_text_color=COLORS["ink"],
        button_secondary_text_color_dark=COLORS["ink"],
        button_secondary_text_color_hover=COLORS["terracotta"],
        button_secondary_text_color_hover_dark=COLORS["terracotta"],
        button_secondary_shadow="none",
        button_secondary_shadow_hover="none",
        button_secondary_shadow_active="none",
        button_cancel_background_fill=STATE_COLORS["todo"]["bg"],
        button_cancel_background_fill_dark=STATE_COLORS["todo"]["bg"],
        button_cancel_background_fill_hover=STATE_COLORS["selected"]["bg"],
        button_cancel_background_fill_hover_dark=STATE_COLORS["selected"]["bg"],
        button_cancel_border_color=COLORS["sand"],
        button_cancel_border_color_dark=COLORS["sand"],
        button_cancel_text_color=COLORS["terracotta"],
        button_cancel_text_color_dark=COLORS["terracotta"],

        # Shadows & Radii
        container_radius="8px",
        embed_radius="8px",
        shadow_drop="0 1px 2px rgba(53, 47, 41, 0.05)",
        shadow_drop_lg="0 8px 24px rgba(53, 47, 41, 0.06)",
        shadow_inset="none",
    )


THEME = _build_theme()


# ---------------------------------------------------------------------------
# Custom CSS (Hobonichi Paper Journal Aesthetic)
# ---------------------------------------------------------------------------

CSS = """
:root {
  color-scheme: light;

  /* Color tokens */
  --hobo-ivory: #FFFDF6;
  --hobo-parchment: #EEE7DA;
  --hobo-paper: #FFFEF9;
  --hobo-ink: #352F29;
  --hobo-sepia: #785D4B;
  --hobo-terracotta: #993C2D;
  --hobo-terracotta-hover: #7F3024;
  --hobo-ink-blue: #315871;
  --hobo-sage: #40654D;
  --hobo-plum: #78527B;
  --hobo-sand: #DFD6C6;

  /* State tokens */
  --state-selected-bg: #F5E9DA;
  --state-selected-text: #993C2D;
  --state-todo-bg: #F1EDE5;
  --state-todo-text: #655D52;
  --state-progress-bg: #E6EFF3;
  --state-progress-text: #315871;
  --state-waiting-bg: #F6ECD4;
  --state-waiting-text: #805C26;
  --state-done-bg: #EAF0E5;
  --state-done-text: #40654D;
  --state-pr-bg: #F3EBF3;
  --state-pr-text: #78527B;

  /* Typography tokens */
  --font-serif: 'Literata', Georgia, 'Times New Roman', serif;
  --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  --font-mono: 'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace;

  /* Spacing tokens */
  --space-xs: 4px;
  --space-sm: 8px;
  --space-md: 12px;
  --space-lg: 16px;
  --space-xl: 24px;
  --space-xxl: 32px;
}

/* Application canvas: warm parchment with subtle drafting desk feel */
html, body, .gradio-container {
  background-color: var(--hobo-parchment) !important;
  color: var(--hobo-ink) !important;
  font-family: var(--font-sans) !important;
  font-size: 14px;
  line-height: 1.55;
  -webkit-font-smoothing: antialiased;
}

/* Centered paper journal sheet */
.gradio-container {
  width: calc(100% - 48px) !important;
  max-width: 1160px !important;
  margin: var(--space-lg) auto !important;
  padding: var(--space-xl) var(--space-xxl) !important;
  background-color: var(--hobo-ivory) !important;
  border: 1px solid var(--hobo-sand) !important;
  border-top: 3px solid var(--hobo-terracotta) !important;
  border-radius: 6px !important;
  box-shadow: 0 1px 2px rgba(53, 47, 41, 0.04), 0 10px 28px rgba(53, 47, 41, 0.05) !important;
}

@media (max-width: 720px) {
  .gradio-container {
    width: 100% !important;
    margin: 0 !important;
    padding: var(--space-lg) !important;
    border-radius: 0 !important;
    border-left: none !important;
    border-right: none !important;
  }
}

/* -------------------------------------------------------------------------
   Hobonichi Planner Header (optional build_header_html() component)
   ------------------------------------------------------------------------- */
.hobo-header {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: var(--space-lg);
  padding-bottom: var(--space-lg);
  margin-bottom: var(--space-xl);
  border-bottom: 1px solid var(--hobo-sand);
}

.hobo-date-block {
  display: flex;
  align-items: baseline;
  gap: var(--space-md);
}

.hobo-date-numeral {
  font-family: var(--font-serif);
  font-size: 56px;
  font-weight: 500;
  line-height: 0.92;
  color: var(--hobo-terracotta);
  letter-spacing: -0.02em;
}

.hobo-date-meta {
  display: flex;
  flex-direction: column;
  gap: 2px;
  font-family: var(--font-mono);
  font-size: 12px;
  font-weight: 400;
  color: var(--hobo-sepia);
  text-transform: uppercase;
  letter-spacing: 0.06em;
}

.hobo-title-block {
  flex: 1;
}

.hobo-page-heading {
  font-family: var(--font-serif) !important;
  font-size: 30px !important;
  font-weight: 500 !important;
  line-height: 1.2 !important;
  color: var(--hobo-ink) !important;
  margin: 0 0 var(--space-xs) 0 !important;
  letter-spacing: -0.01em;
}

.hobo-subtitle {
  font-family: var(--font-sans);
  font-size: 14px;
  font-weight: 400;
  color: var(--hobo-sepia);
  margin: 0;
}

.hobo-badges {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: var(--space-sm);
  margin-top: var(--space-sm);
}

.hobo-badge {
  display: inline-flex;
  align-items: center;
  gap: var(--space-xs);
  padding: 2px 8px;
  border-radius: 4px;
  font-family: var(--font-mono);
  font-size: 11px;
  font-weight: 500;
  letter-spacing: 0.02em;
}

.hobo-badge--done { background: var(--state-done-bg); color: var(--state-done-text); }
.hobo-badge--progress { background: var(--state-progress-bg); color: var(--state-progress-text); }
.hobo-badge--selected { background: var(--state-selected-bg); color: var(--state-selected-text); }
.hobo-badge--todo { background: var(--state-todo-bg); color: var(--state-todo-text); }
.hobo-badge--waiting { background: var(--state-waiting-bg); color: var(--state-waiting-text); }
.hobo-badge--pr { background: var(--state-pr-bg); color: var(--state-pr-text); }

/* Default Gradio ChatInterface title & description styling */
.gradio-container h1 {
  font-family: var(--font-serif) !important;
  font-size: 30px !important;
  font-weight: 500 !important;
  color: var(--hobo-ink) !important;
  letter-spacing: -0.01em;
  margin-bottom: var(--space-xs) !important;
}

.gradio-container h2 {
  font-family: var(--font-serif) !important;
  font-size: 24px !important;
  font-weight: 400 !important;
  color: var(--hobo-ink) !important;
}

.gradio-container h3 {
  font-family: var(--font-serif) !important;
  font-size: 19px !important;
  font-weight: 500 !important;
  color: var(--hobo-ink) !important;
}

/* -------------------------------------------------------------------------
   Chatbot Paper Surface (Subtle Hobonichi Graph Grid)
   NOTE: In Gradio 6, `.chatbot` is also used on inner markdown prose spans,
   so we target `[role="log"]` / `.bubble-wrap` instead of bare `.chatbot`.
   ------------------------------------------------------------------------- */
.block:has([role="log"]) {
  background-color: var(--hobo-ivory) !important;
  border: 1px solid var(--hobo-sand) !important;
  border-radius: 6px !important;
  padding: 0 !important;
  box-shadow: none !important;
  overflow: hidden;
}

.block:has([role="log"]) .bubble-wrap,
.block:has([role="log"]) .panel-wrap {
  background-color: var(--hobo-ivory) !important;
  background-image:
    linear-gradient(to right, rgba(223, 214, 198, 0.24) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(223, 214, 198, 0.24) 1px, transparent 1px) !important;
  background-size: 24px 24px !important;
  padding: 44px var(--space-xl) var(--space-lg) var(--space-xl) !important;
}

/* Strip Gradio's default borders/backgrounds from every inner message wrapper */
.block:has([role="log"]) .message-row,
.block:has([role="log"]) .flex-wrap,
.block:has([role="log"]) .message-content,
.block:has([role="log"]) .prose,
.block:has([role="log"]) .prose.chatbot,
.block:has([role="log"]) .prose.md,
.block:has([role="log"]) [data-testid="bot"],
.block:has([role="log"]) [data-testid="user"] {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
  padding: 0 !important;
  margin: 0 !important;
  border-radius: 0 !important;
  opacity: 1 !important;
}

.block:has([role="log"]) .message-wrap {
  gap: var(--space-lg) !important;
  margin-bottom: var(--space-lg) !important;
}

/* Reset spacing on bubble rows so they use available space cleanly */
.block:has([role="log"]) .message-row.bubble {
  margin: 0 0 var(--space-sm) 0 !important;
  max-width: 100% !important;
}

.block:has([role="log"]) .message-row.bot-row {
  align-self: stretch !important;
  width: 100% !important;
}

.block:has([role="log"]) .message-row.bot-row .flex-wrap,
.block:has([role="log"]) .message-row.bot-row .message.bot {
  width: 100% !important;
}

.block:has([role="log"]) .message-row.user-row {
  align-self: flex-end !important;
  max-width: 78% !important;
}

/* Assistant message: single clean journal card */
.block:has([role="log"]) .message-row.bot-row .message.bot {
  background-color: var(--hobo-paper) !important;
  color: var(--hobo-ink) !important;
  border: 1px solid var(--hobo-sand) !important;
  border-left: 3px solid var(--hobo-sepia) !important;
  border-radius: 4px 6px 6px 4px !important;
  padding: var(--space-md) var(--space-lg) !important;
  box-shadow: 0 1px 2px rgba(53, 47, 41, 0.04) !important;
  text-align: left !important;
}

/* Journal prose inside assistant replies */
.block:has([role="log"]) .message-row.bot-row .message.bot p,
.block:has([role="log"]) .message-row.bot-row .message.bot li {
  font-family: var(--font-serif) !important;
  font-size: 16px !important;
  font-weight: 400 !important;
  line-height: 1.65 !important;
  color: var(--hobo-ink) !important;
  margin: 0 !important;
}

.block:has([role="log"]) .message-row.bot-row .message.bot p + p,
.block:has([role="log"]) .message-row.bot-row .message.bot ul,
.block:has([role="log"]) .message-row.bot-row .message.bot ol {
  margin-top: var(--space-sm) !important;
}

.block:has([role="log"]) .message-row.bot-row .message.bot ul,
.block:has([role="log"]) .message-row.bot-row .message.bot ol {
  padding-left: 1.25rem !important;
}

.block:has([role="log"]) .message-row.bot-row .message.bot li + li {
  margin-top: var(--space-xs) !important;
}

.block:has([role="log"]) .message-row.bot-row .message.bot strong {
  color: var(--hobo-ink) !important;
  font-weight: 600 !important;
}

/* User message: single clean highlighted card */
.block:has([role="log"]) .message-row.user-row .message.user {
  background-color: var(--state-selected-bg) !important;
  color: var(--hobo-ink) !important;
  border: 1px solid var(--hobo-sand) !important;
  border-right: 3px solid var(--hobo-terracotta) !important;
  border-radius: 6px 4px 4px 6px !important;
  padding: var(--space-sm) var(--space-lg) !important;
  box-shadow: none !important;
}

.block:has([role="log"]) .message-row.user-row .message.user p {
  font-family: var(--font-sans) !important;
  font-size: 14px !important;
  font-weight: 400 !important;
  line-height: 1.55 !important;
  color: var(--hobo-ink) !important;
  margin: 0 !important;
}

/* Copy / feedback icon row tucked neatly below each message */
.block:has([role="log"]) .message-buttons {
  margin-top: var(--space-xs) !important;
  padding: 0 !important;
}

.block:has([role="log"]) .message-buttons .icon-button-wrapper {
  margin: 0 !important;
}

/* Subtle paper scroll-down arrow */
.block:has([role="log"]) .scroll-down-button-container button {
  background-color: var(--hobo-paper) !important;
  color: var(--hobo-sepia) !important;
  border: 1px solid var(--hobo-sand) !important;
  box-shadow: 0 2px 6px rgba(53, 47, 41, 0.08) !important;
}

/* Links & inline code inside messages */
.block:has([role="log"]) a,
.gradio-container a {
  color: var(--hobo-ink-blue) !important;
  text-decoration: underline;
  text-decoration-color: rgba(49, 88, 113, 0.35);
  text-underline-offset: 2px;
}

.block:has([role="log"]) a:hover,
.gradio-container a:hover {
  color: var(--hobo-terracotta) !important;
  text-decoration-color: var(--hobo-terracotta);
}

.block:has([role="log"]) code,
.gradio-container code {
  font-family: var(--font-mono) !important;
  font-size: 12px !important;
  background-color: var(--state-todo-bg) !important;
  color: var(--hobo-ink) !important;
  border: 1px solid var(--hobo-sand);
  border-radius: 4px;
  padding: 1px 5px;
}

.block:has([role="log"]) pre,
.gradio-container pre {
  font-family: var(--font-mono) !important;
  font-size: 12px !important;
  background-color: var(--state-todo-bg) !important;
  border: 1px solid var(--hobo-sand) !important;
  border-radius: 6px !important;
  padding: var(--space-md) !important;
}

/* -------------------------------------------------------------------------
   Input Composer & Buttons
   ------------------------------------------------------------------------- */
/* Base inputs outside the chat composer */
textarea,
input[type="text"] {
  background-color: var(--hobo-paper) !important;
  color: var(--hobo-ink) !important;
  border: 1px solid var(--hobo-sand) !important;
  border-radius: 6px !important;
  font-family: var(--font-sans) !important;
  font-size: 14px !important;
  padding: var(--space-md) !important;
  transition: border-color 140ms ease, box-shadow 140ms ease;
}

textarea:focus,
input[type="text"]:focus {
  border-color: var(--hobo-terracotta) !important;
  box-shadow: 0 0 0 3px var(--state-selected-bg) !important;
  outline: none !important;
}

textarea::placeholder,
input[type="text"]::placeholder {
  color: var(--hobo-sepia) !important;
  opacity: 0.85;
}

/* Unify Gradio 6's nested gr-group > gr-group > styler > row > block > label
   into a single crisp paper card with zero nested borders or sand fill. */
.gr-group:has(> .gr-group .input-container) {
  background-color: var(--hobo-paper) !important;
  border: 1px solid var(--hobo-sand) !important;
  border-radius: 6px !important;
  padding: var(--space-xs) var(--space-sm) var(--space-xs) var(--space-md) !important;
  box-shadow: none !important;
  overflow: visible !important;
  transition: border-color 140ms ease, box-shadow 140ms ease;
}

.gr-group:has(> .gr-group .input-container):focus-within {
  border-color: var(--hobo-terracotta) !important;
  box-shadow: 0 0 0 3px var(--state-selected-bg) !important;
}

/* Strip Gradio's nested inner .gr-group, .styler (which has sand bg!), .row, .block, label */
.gr-group:has(.input-container) .gr-group,
.gr-group:has(.input-container) .styler,
.gr-group:has(.input-container) .row,
.gr-group:has(.input-container) .block,
.gr-group:has(.input-container) .form,
.gr-group:has(.input-container) label,
.block:has(.input-container) {
  background: transparent !important;
  border: none !important;
  border-radius: 0 !important;
  padding: 0 !important;
  margin: 0 !important;
  box-shadow: none !important;
}

.gr-group:has(.input-container) label.container.show_textbox_border textarea,
.gr-group:has(.input-container) label.container.show_textbox_border input,
.input-container textarea,
.input-container input[type="text"] {
  background: transparent !important;
  color: var(--hobo-ink) !important;
  border: none !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  font-family: var(--font-sans) !important;
  font-size: 14px !important;
  line-height: 1.5 !important;
  padding: var(--space-sm) var(--space-xs) !important;
  margin: 0 !important;
}

.gr-group:has(.input-container) label.container.show_textbox_border textarea:focus,
.gr-group:has(.input-container) label.container.show_textbox_border input:focus,
.input-container textarea:focus,
.input-container input[type="text"]:focus {
  border: none !important;
  box-shadow: none !important;
  outline: none !important;
}

.input-container {
  display: flex !important;
  align-items: center !important;
  gap: var(--space-sm) !important;
  padding: 0 !important;
  background: transparent !important;
}

button.primary,
button[aria-label="Submit"],
.submit-button {
  background-color: var(--hobo-terracotta) !important;
  color: var(--hobo-ivory) !important;
  border: 1px solid var(--hobo-terracotta) !important;
  border-radius: 6px !important;
  font-family: var(--font-sans) !important;
  font-size: 13px !important;
  font-weight: 600 !important;
  transition: background-color 140ms ease, border-color 140ms ease;
}

.input-container .submit-button,
.input-container .stop-button {
  width: 34px !important;
  height: 34px !important;
  min-width: 34px !important;
  padding: 0 !important;
  margin: 0 !important;
  flex-shrink: 0 !important;
  align-self: center !important;
}

button.primary:hover,
button[aria-label="Submit"]:hover,
.submit-button:hover {
  background-color: var(--hobo-terracotta-hover) !important;
  border-color: var(--hobo-terracotta-hover) !important;
}

/* Example prompt chips: understated planner tabs */
.examples button,
.gallery-item,
[data-testid="example-button"] {
  background-color: var(--hobo-paper) !important;
  color: var(--hobo-ink) !important;
  border: 1px solid var(--hobo-sand) !important;
  border-radius: 6px !important;
  font-family: var(--font-sans) !important;
  font-size: 13px !important;
  font-weight: 400 !important;
  padding: var(--space-sm) var(--space-md) !important;
  transition: background-color 140ms ease, border-color 140ms ease, color 140ms ease;
}

.examples button:hover,
.gallery-item:hover,
[data-testid="example-button"]:hover {
  background-color: var(--state-selected-bg) !important;
  border-color: var(--hobo-terracotta) !important;
  color: var(--state-selected-text) !important;
}

/* Metadata, labels, timestamps */
label > span,
.label,
.meta-text,
.chatbot .timestamp {
  font-family: var(--font-mono) !important;
  font-size: 12px !important;
  font-weight: 400 !important;
  color: var(--hobo-sepia) !important;
}

/* Subtle warm scrollbars */
::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}

::-webkit-scrollbar-track {
  background: var(--hobo-ivory);
}

::-webkit-scrollbar-thumb {
  background: var(--hobo-sand);
  border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
  background: var(--hobo-sepia);
}

/* Keep footer quiet and understated */
footer {
  margin-top: var(--space-lg) !important;
  padding-top: var(--space-md) !important;
  border-top: 1px solid var(--hobo-sand) !important;
  font-family: var(--font-mono) !important;
  font-size: 11px !important;
  color: var(--hobo-sepia) !important;
  opacity: 0.75;
}
"""


# ---------------------------------------------------------------------------
# Optional Hobonichi Planner Header Component
# ---------------------------------------------------------------------------

def build_header_html(
    name: str = "Kimberly Lopez",
    subtitle: str = "AI Digital Twin · Software Engineer II · AI & Agentic Workflows",
    status_label: str = "OPEN TO CONNECT",
    location: str = "LA UNION, PH",
    date: datetime | None = None,
) -> str:
    """Return an HTML header styled like a Hobonichi daily journal page."""
    now = date or datetime.now()
    day_num = f"{now.day:02d}"
    month_year = now.strftime("%b %Y")
    weekday = now.strftime("%A")

    return f"""
    <header class="hobo-header">
      <div class="hobo-title-block">
        <h1 class="hobo-page-heading">{name}</h1>
        <p class="hobo-subtitle">{subtitle}</p>
        <div class="hobo-badges">
          <span class="hobo-badge hobo-badge--done">● {status_label}</span>
          <span class="hobo-badge hobo-badge--progress">{location}</span>
          <span class="hobo-badge hobo-badge--todo">DIGITAL TWIN</span>
        </div>
      </div>
      <div class="hobo-date-block" aria-label="Today's date">
        <span class="hobo-date-numeral">{day_num}</span>
        <div class="hobo-date-meta">
          <span>{month_year}</span>
          <span>{weekday}</span>
        </div>
      </div>
    </header>
    """
