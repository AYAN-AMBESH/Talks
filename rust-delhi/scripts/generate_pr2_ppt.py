from datetime import datetime
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt


OUTPUT = Path("d:/Projects/patina/PR2_Contribution_Summary.pptx")
PR_URL = "https://github.com/keogami/patina/pull/2"
AUTHOR = "AYAN-AMBESH"

COMMITS = [
    {
        "sha": "af72eaf",
        "date": "2026-05-09T13:42:29Z",
        "message": "fix(home): prevent duplicate key handling and stabilize pane navigation",
        "url": "https://github.com/keogami/patina/commit/af72eaf621d75c0be1a43d466a51c9a63ea1a2be",
    },
    {
        "sha": "d7d14d6",
        "date": "2026-05-20T00:47:09Z",
        "message": "feat: enhance scroll state management and refactor selection scrolling logic (assisted by AI)",
        "url": "https://github.com/keogami/patina/commit/d7d14d69c0289e33364a3f50fd188af38872bcb9",
    },
    {
        "sha": "ceed54c",
        "date": "2026-05-20T01:49:22Z",
        "message": "feat: enhance scroll state management and add tests for scrolling behavior (assisted by AI)",
        "url": "https://github.com/keogami/patina/commit/ceed54c50e5b4d616cc68b24196048a3694c9188",
    },
    {
        "sha": "07b1dce",
        "date": "2026-05-20T02:00:31Z",
        "message": "feat(tests): add scroll tests for selected_scroll and stateful scrolling behavior (assisted by AI)",
        "url": "https://github.com/keogami/patina/commit/07b1dce1eb8ef2f552a144b39209ff8fc994bed1",
    },
    {
        "sha": "4057179",
        "date": "2026-05-20T02:43:33Z",
        "message": "feat(scroll): refactor scroll state management and simplify selection handling",
        "url": "https://github.com/keogami/patina/commit/40571799e0dc7d1bf0f456cfbb4a3441ba93c0ba",
    },
    {
        "sha": "38ae9a4",
        "date": "2026-05-20T02:57:22Z",
        "message": "refactor: reorganize imports and improve readability in home and utils modules",
        "url": "https://github.com/keogami/patina/commit/38ae9a4b86739aa5238d0df7e1ede4a724eafa26",
    },
    {
        "sha": "ed1808e",
        "date": "2026-05-20T03:00:09Z",
        "message": "feat: add dead code allowance for Theme struct and max method in BrailleSparkline",
        "url": "https://github.com/keogami/patina/commit/ed1808e9610e9991f89718dda7915893009835b6",
    },
]

REVIEW_CHALLENGES = [
    "Review requested changes at 2026-05-20 02:24 UTC, requiring quick iteration before merge.",
    "Clarified unnecessary/unclear additions (e.g., reviewer asked 'what is this for?').",
    "Adjusted scroll-state update logic after concern about updating both lists when only one pane is active.",
    "Reduced/cleaned test and utility scope when reviewer suggested removing obsolete selected_scroll paths.",
]

OUTCOMES = [
    "PR merged successfully into keogami:feat/ui-setup.",
    "7 commits authored by AYAN-AMBESH.",
    "Keyboard navigation issue fixed and pane switching stabilized.",
    "Scroll behavior refactored and test coverage expanded.",
]

CODE_REFERENCES = [
    {
        "title": "Code Reference: Home Input Handling",
        "subtitle": "src/application/home.rs (KeyEventKind::Press filter)",
        "code": """match ev {
    ratatui::crossterm::event::Event::Key(key_event)
        if key_event.kind != ratatui::crossterm::event::KeyEventKind::Press =>
    {
        // Ignore key release/repeat events to avoid double-processing.
    }
    ratatui::crossterm::event::Event::Key(key_event)
        if key_event.code.is_char('j') =>
    {
        self.selected = self.selected.down(con_len, avail_len);
        self.sync_scroll_states(ctx.connection_maxitem);
    }
    ratatui::crossterm::event::Event::Key(key_event)
        if key_event.code.is_char('k') =>
    {
        self.selected = self.selected.up(con_len, avail_len);
        self.sync_scroll_states(ctx.connection_maxitem);
    }
}""",
    },
    {
        "title": "Code Reference: Scroll Window Logic",
        "subtitle": "src/application/utils.rs (selected_scroll_with_anchor)",
        "code": """pub(crate) fn selected_scroll_with_anchor(
    items: usize,
    max_items: usize,
    selected: Option<usize>,
    window_start: usize,
) -> (Range<usize>, usize) {
    if max_items == 0 { return (0..0, 0); }
    if items <= max_items { return (0..items, 0); }

    let Some(selected) = selected else {
        return (0..max_items.min(items), 0);
    };

    let max_start = items - max_items;
    let mut start = window_start.min(max_start);
    let end = start + max_items;

    if selected < start { start = selected; }
    else if selected >= end { start = selected + 1 - max_items; }

    start = start.min(max_start);
    (start..(start + max_items), start)
}""",
    },
    {
        "title": "Code Reference: Scroll Tests",
        "subtitle": "src/tests/scroll.rs (stateful behavior checks)",
        "code": """#[test]
fn stateful_scrolling_down_updates_window_start() {
    let state = ScrollState {
        last_selected: Some(3),
        window_start: 1,
    };

    let (range, new_state) = selected_scroll_with_direction(10, 3, Some(5), state);

    assert_eq!(range, 3..6);
    assert_eq!(new_state.last_selected, Some(5));
    assert_eq!(new_state.window_start, 3);
}""",
    },
]


def add_bg(slide, color=(245, 247, 250)):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(*color)


def add_title(slide, title, subtitle=None):
    title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.35), Inches(12.0), Inches(0.8))
    p = title_box.text_frame.paragraphs[0]
    run = p.add_run()
    run.text = title
    run.font.size = Pt(34)
    run.font.bold = True
    run.font.color.rgb = RGBColor(22, 38, 67)

    if subtitle:
        sub_box = slide.shapes.add_textbox(Inches(0.65), Inches(1.1), Inches(11.5), Inches(0.5))
        ps = sub_box.text_frame.paragraphs[0]
        rs = ps.add_run()
        rs.text = subtitle
        rs.font.size = Pt(16)
        rs.font.color.rgb = RGBColor(58, 73, 99)


def add_bullets(slide, items, x=0.9, y=1.8, w=11.4, h=5.0, font_size=22):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.clear()

    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.level = 0
        p.space_after = Pt(10)
        p.font.size = Pt(font_size)
        p.font.color.rgb = RGBColor(30, 41, 59)


def add_commit_table(slide, commits):
    rows = len(commits) + 1
    cols = 4
    table_shape = slide.shapes.add_table(rows, cols, Inches(0.5), Inches(1.6), Inches(12.3), Inches(5.3))
    table = table_shape.table

    table.columns[0].width = Inches(1.3)
    table.columns[1].width = Inches(2.1)
    table.columns[2].width = Inches(6.8)
    table.columns[3].width = Inches(2.1)

    headers = ["SHA", "UTC Date", "Message", "Commit Link"]
    for c, header in enumerate(headers):
        cell = table.cell(0, c)
        cell.text = header
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(22, 38, 67)
        p = cell.text_frame.paragraphs[0]
        p.font.bold = True
        p.font.size = Pt(12)
        p.font.color.rgb = RGBColor(255, 255, 255)

    for r, commit in enumerate(commits, start=1):
        dt = datetime.strptime(commit["date"], "%Y-%m-%dT%H:%M:%SZ")
        row_values = [
            commit["sha"],
            dt.strftime("%Y-%m-%d %H:%M"),
            commit["message"],
            commit["url"],
        ]
        for c, value in enumerate(row_values):
            cell = table.cell(r, c)
            cell.text = value
            if r % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(239, 244, 255)
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(10)
            p.font.color.rgb = RGBColor(17, 24, 39)


def add_timeline(slide, commits):
    x0 = Inches(0.9)
    y = Inches(3.2)
    width = Inches(11.0)
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x0, y, width, Inches(0.08))
    line.fill.solid()
    line.fill.fore_color.rgb = RGBColor(36, 99, 235)
    line.line.fill.background()

    gap = width / max(len(commits) - 1, 1)
    for i, commit in enumerate(commits):
        xi = x0 + gap * i
        dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, xi - Inches(0.08), y - Inches(0.12), Inches(0.18), Inches(0.18))
        dot.fill.solid()
        dot.fill.fore_color.rgb = RGBColor(15, 23, 42)
        dot.line.fill.background()

        label = slide.shapes.add_textbox(xi - Inches(0.5), y + Inches(0.15), Inches(1.0), Inches(0.8))
        p = label.text_frame.paragraphs[0]
        p.text = commit["sha"]
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = RGBColor(30, 41, 59)


def add_code_block(slide, title, subtitle, code):
    add_bg(slide, (249, 250, 251))
    add_title(slide, title, subtitle)

    box = slide.shapes.add_textbox(Inches(0.65), Inches(1.65), Inches(12.0), Inches(5.45))
    tf = box.text_frame
    tf.word_wrap = False
    tf.clear()

    p = tf.paragraphs[0]
    p.text = code
    p.font.name = "Consolas"
    p.font.size = Pt(12)
    p.font.color.rgb = RGBColor(17, 24, 39)


def build_deck(output: Path):
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    blank = prs.slide_layouts[6]

    s1 = prs.slides.add_slide(blank)
    add_bg(s1, (235, 244, 255))
    add_title(s1, "PR #2 Contribution Summary", "fix(home): prevent duplicate key handling and stabilize pane navigation")
    add_bullets(
        s1,
        [
            f"Author: {AUTHOR}",
            "Repository: keogami/patina",
            "Branch: feat/ui-setup -> feat/ui-setup",
            "Status: Merged on 2026-05-20",
            f"PR Link: {PR_URL}",
        ],
        y=1.9,
        font_size=20,
    )

    s2 = prs.slides.add_slide(blank)
    add_bg(s2)
    add_title(s2, "All Commits You Authored", "Source: GitHub PR commits API")
    add_commit_table(s2, COMMITS)

    s3 = prs.slides.add_slide(blank)
    add_bg(s3, (248, 250, 252))
    add_title(s3, "Commit Timeline", "May 9, 2026 -> May 20, 2026")
    add_timeline(s3, COMMITS)
    add_bullets(s3, ["Progression shows: bug fix -> scroll refactor -> tests -> cleanup/readability adjustments."], y=4.4, font_size=18)

    s4 = prs.slides.add_slide(blank)
    add_bg(s4, (255, 247, 237))
    add_title(s4, "Challenges Faced", "Inferred from PR description + review comments")
    add_bullets(s4, REVIEW_CHALLENGES, font_size=21)

    s5 = prs.slides.add_slide(blank)
    add_bg(s5)
    add_title(s5, "Key Technical Fixes", "Home screen and scroll behavior")
    add_bullets(
        s5,
        [
            "Filtered key handling to only process KeyEventKind::Press to prevent duplicate transitions.",
            "Stabilized j/k list movement and Tab pane switching behavior.",
            "Refactored scroll-state logic and simplified selection handling.",
            "Added/updated scroll behavior tests to validate edge cases.",
        ],
        font_size=21,
    )

    s6 = prs.slides.add_slide(blank)
    add_bg(s6, (236, 253, 245))
    add_title(s6, "Review Iteration Story", "How requested changes were handled")
    add_bullets(
        s6,
        [
            "Initial state: CHANGES_REQUESTED from repo owner.",
            "Action: rapid follow-up commits to clarify intent and simplify behavior.",
            "Action: import/readability refactor to improve maintainability.",
            "Action: dead code allowance updates to pass checks and reduce noise.",
            "Result: final checks passed and PR merged.",
        ],
        font_size=20,
    )

    s7 = prs.slides.add_slide(blank)
    add_bg(s7, (239, 246, 255))
    add_title(s7, "Outcomes", "Final impact of the PR")
    add_bullets(s7, OUTCOMES, font_size=22)

    for ref in CODE_REFERENCES:
        s_code = prs.slides.add_slide(blank)
        add_code_block(s_code, ref["title"], ref["subtitle"], ref["code"])

    s8 = prs.slides.add_slide(blank)
    add_bg(s8, (30, 41, 59))
    add_title(s8, "Links", "Reference material")
    add_bullets(
        s8,
        [
            f"PR: {PR_URL}",
            "Merged commit: https://github.com/keogami/patina/commit/ddc78e689f9c791e1f55817279824627e08e181b",
            "Reviews API: https://api.github.com/repos/keogami/patina/pulls/2/reviews",
            "Comments API: https://api.github.com/repos/keogami/patina/pulls/2/comments",
        ],
        font_size=16,
    )

    output.parent.mkdir(parents=True, exist_ok=True)
    prs.save(output)


if __name__ == "__main__":
    build_deck(OUTPUT)
    print(f"Created: {OUTPUT}")
