import sys
from pathlib import Path
import numpy as np
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from demo.lowlight_demo import enhance, synthetic_scene, comparison


def test_off_preserves_input():
    frame = synthetic_scene()
    assert np.array_equal(enhance(frame, "off"), frame)

@pytest.mark.parametrize("mode", ["auto", "color", "mono", "green"])
def test_black_stays_black(mode):
    assert not enhance(np.zeros((32, 32, 3), np.uint8), mode).any()

@pytest.mark.parametrize("mode", ["auto", "color", "mono", "green"])
def test_shape_type_and_input_unchanged(mode):
    frame = synthetic_scene()
    original = frame.copy()
    output = enhance(frame, mode)
    assert output.shape == frame.shape and output.dtype == np.uint8
    assert np.array_equal(frame, original)


def test_brightness_on_synthetic_scene():
    frame = synthetic_scene()
    assert enhance(frame, "color").mean() > frame.mean()


def test_invalid_mode():
    with pytest.raises(ValueError):
        enhance(synthetic_scene(), "unknown")


def test_comparison():
    assert comparison().shape == (580, 760, 3)
