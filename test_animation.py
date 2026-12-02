import matplotlib.pyplot as plt
import numpy as np

import animate_sir
import sir


def test_frames_sweep_both_directions_without_duplicating_endpoints():
    frames = animate_sir.animation_frames()
    assert frames == list(range(101)) + list(range(99, 0, -1))
    assert abs(frames[-1] - frames[0]) == 1


def test_frames_slow_down_symmetrically_near_turning_points():
    assert animate_sir.frame_duration(0) > animate_sir.frame_duration(10)
    assert animate_sir.frame_duration(10) > animate_sir.frame_duration(15)
    assert animate_sir.frame_duration(100) == animate_sir.frame_duration(0)
    assert animate_sir.frame_duration(90) == animate_sir.frame_duration(10)


def test_plot_updates_curves_peak_and_labels():
    fig, update = animate_sir.create_figure()
    try:
        ax = fig.axes[0]
        for beta in (0, 0.3, 1):
            update(beta)
            t, populations = sir.simulate(beta)
            for line, population in zip(ax.lines[:3], populations):
                np.testing.assert_array_equal(line.get_ydata(), population)
            peak = np.argmax(populations[1])
            assert ax.lines[3].get_xdata() == [t[peak], t[peak]]
            assert ax.texts[0].xy == (t[peak], populations[1, peak])
            assert ax.texts[0].get_text() == f"Peak: day {t[peak]:.0f}"
            assert f"{beta:.2f}" in ax.get_title()
            assert f"{beta / sir.GAMMA:.1f}" in ax.get_title()
    finally:
        plt.close(fig)
