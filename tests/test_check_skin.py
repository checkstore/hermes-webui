"""Check skin: Polaris admin palette; product default theme=light + skin=check."""

from pathlib import Path

REPO = Path(__file__).parent.parent
CSS = (REPO / "static" / "style.css").read_text(encoding="utf-8")
BOOT_JS = (REPO / "static" / "boot.js").read_text(encoding="utf-8")
INDEX_HTML = (REPO / "static" / "index.html").read_text(encoding="utf-8")
CONFIG_PY = (REPO / "api" / "config.py").read_text(encoding="utf-8")
I18N_JS = (REPO / "static" / "i18n.js").read_text(encoding="utf-8")


def test_check_skin_present_in_picker_list():
    assert "{name:'Check'" in BOOT_JS
    assert "value:'check'" in BOOT_JS
    assert "'#303030','#F1F1F1','#5B4B8A'" in BOOT_JS


def test_check_skin_in_client_and_server_allowlists():
    assert "check:1" in INDEX_HTML
    assert '"check"' in CONFIG_PY
    assert "/check/" in I18N_JS or "geist-contrast/check" in I18N_JS


def test_check_skin_palette_has_light_and_dark_tokens():
    assert ':root[data-skin="check"]{' in CSS
    assert ':root.dark[data-skin="check"]{' in CSS
    assert "--background:0 0% 94.5%" in CSS
    assert "--sidebar-background:0 0% 92.2%" in CSS
    assert "--ai-surface:250 60% 97%" in CSS
    assert "--primary:131 99% 44%" in CSS  # dark neon primary


def test_check_is_product_default_light_theme():
    """Check Brain fork defaults to light + check (not Hermes dark gold)."""
    init_script_idx = INDEX_HTML.find("var themes=")
    end_idx = INDEX_HTML.find("</script>", init_script_idx)
    init_block = INDEX_HTML[init_script_idx:end_idx]
    assert "||'light'" in init_block
    assert "||'check'" in init_block
    assert '"theme": "light"' in CONFIG_PY or '"theme":"light"' in CONFIG_PY
    assert '"skin": "check"' in CONFIG_PY or '"skin":"check"' in CONFIG_PY


def test_check_design_system_doc_exists():
    doc = REPO / "docs" / "CHECK-DESIGN-SYSTEM.md"
    assert doc.is_file()
    text = doc.read_text(encoding="utf-8")
    assert "theme=light" in text and "skin=check" in text
    assert "Inter" in text


def test_check_shell_s2_labeled_rail_and_main_card():
    """S2 shell: wide labeled rail + main chat card on gray chrome."""
    assert "Repurpose .has-tooltip::after as an inline Polaris label" in CSS
    assert "position:static!important" in CSS
    assert ':root[data-skin="check"] .main-view' in CSS or '#mainChat.main-view' in CSS
    assert 'content:"Check Brain"' in CSS  # rail brand label
    assert "justify-content:flex-start!important" in CSS  # dense empty state
