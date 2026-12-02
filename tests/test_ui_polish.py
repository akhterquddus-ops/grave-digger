"""Tests for the ui-polish helpers in gravedigger.ui.views."""

from __future__ import annotations

import pytest

from gravedigger.ui.views import PLAIN_NAME, PORT_OF, legend_row_html, panel_title


def test_plain_name_covers_every_unit() -> None:
    assert set(PLAIN_NAME) == set(PORT_OF)
    assert PLAIN_NAME["p_taxes"] == "Duty and GST"
    assert PLAIN_NAME["p_gen_bill"] == "Make the bill"


@pytest.mark.parametrize("unit", sorted(PORT_OF))
def test_panel_title_keeps_unit_name(unit: str) -> None:
    title = panel_title(unit, 3)
    assert title == f"{unit} · {PLAIN_NAME[unit]} · 3 rules"


def test_panel_title_singular_and_zero() -> None:
    assert panel_title("f_lps", 1) == "f_lps · Late payment surcharge · 1 rule"
    assert panel_title("f_lps", 0).endswith("0 rules")


def test_legend_row_is_one_row_with_all_labels() -> None:
    row = legend_row_html()
    for label in ("calls", "reads", "writes", "uses", "hides errors"):
        assert label in row
    assert "title=" not in row
    assert "Looks up information in a table." in row
