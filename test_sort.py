import pytest
from sort import sort


# --- STANDARD packages (neither bulky nor heavy) ---

def test_standard_small_light():
    assert sort(10, 10, 10, 5) == "STANDARD"


def test_standard_just_under_volume_threshold():
    # 99 * 100 * 100 = 990,000 < 1,000,000
    assert sort(99, 100, 100, 19) == "STANDARD"


def test_standard_just_under_dimension_threshold():
    # Each dimension under 150, volume = 149 * 50 * 50 = 372,500 < 1,000,000
    assert sort(149, 50, 50, 19) == "STANDARD"


def test_standard_zero_mass():
    assert sort(10, 10, 10, 0) == "STANDARD"


# --- SPECIAL packages (bulky only) ---

def test_special_bulky_by_volume():
    # 100 * 100 * 100 = 1,000,000 — exactly at threshold
    assert sort(100, 100, 100, 10) == "SPECIAL"


def test_special_bulky_by_single_dimension():
    assert sort(150, 1, 1, 1) == "SPECIAL"


def test_special_bulky_by_height():
    assert sort(1, 150, 1, 1) == "SPECIAL"


def test_special_bulky_by_length():
    assert sort(1, 1, 150, 1) == "SPECIAL"


def test_special_bulky_volume_over_threshold():
    assert sort(200, 200, 200, 5) == "SPECIAL"


# --- SPECIAL packages (heavy only) ---

def test_special_heavy_exact_threshold():
    assert sort(10, 10, 10, 20) == "SPECIAL"


def test_special_heavy_over_threshold():
    assert sort(10, 10, 10, 50) == "SPECIAL"


# --- REJECTED packages (both bulky and heavy) ---

def test_rejected_bulky_volume_and_heavy():
    assert sort(100, 100, 100, 20) == "REJECTED"


def test_rejected_bulky_dimension_and_heavy():
    assert sort(150, 1, 1, 20) == "REJECTED"


def test_rejected_very_large_and_heavy():
    assert sort(200, 200, 200, 100) == "REJECTED"


# --- Edge cases ---

def test_all_zeros():
    assert sort(0, 0, 0, 0) == "STANDARD"


def test_one_dimension_zero():
    assert sort(0, 100, 100, 10) == "STANDARD"


def test_float_dimensions():
    assert sort(99.9, 100, 100, 19.9) == "STANDARD"


def test_float_at_boundary():
    # mass exactly 20.0 → heavy; volume under threshold → SPECIAL
    assert sort(10, 10, 10, 20.0) == "SPECIAL"
