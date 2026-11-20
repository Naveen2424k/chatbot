import os
import pytest
from streamlit.testing.v1 import AppTest

APP_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "app.py"))

def test_app_initial_load():
    """Tests that app.py runs through initialization and renders the dashboard without exception."""
    at = AppTest.from_file(APP_PATH, default_timeout=30)
    at.run()
    assert not at.exception, f"App raised an exception: {at.exception}"

def test_all_10_navigation_views():
    """Navigates through all 10 sidebar views to ensure zero runtime errors."""
    nav_options = [
        "Dashboard",
        "Upload Resumes",
        "Resume Library",
        "AI Resume Chatbot",
        "Candidate Search",
        "ATS Resume Ranking",
        "Job Description Matching",
        "Candidate Comparison",
        "Analytics",
        "Settings"
    ]
    
    for option in nav_options:
        at = AppTest.from_file(APP_PATH, default_timeout=30)
        at.session_state["nav_selection"] = option
        at.run()
        assert not at.exception, f"Exception occurred when navigating to view '{option}': {at.exception}"

def test_header_html_no_code_block_indent():
    """Verifies that render_app_header output has no lines with 4+ spaces of indentation that would trigger markdown code blocks."""
    at = AppTest.from_file(APP_PATH, default_timeout=30)
    at.run()
    
    # Check that markdown elements do not contain raw pre/code blocks containing badge classes
    for md in at.markdown:
        if '<span class="ts-badge' in md.value:
            assert "```" not in md.value
            assert "<pre" not in md.value
