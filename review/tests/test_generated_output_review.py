"""Regressions for recorded legend/footer collisions and input-mode metadata."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
PYTHON = ROOT / 'ACS_Examples_Builder/examples/python'


def load_module(folder, name):
    # Each standalone example family owns its own `common` package.
    for key in list(sys.modules):
        if key == 'common' or key.startswith('common.'):
            del sys.modules[key]
    path = PYTHON / folder / (name + '.py')
    sys.path.insert(0, str(path.parent))
    try:
        spec = importlib.util.spec_from_file_location('review_' + name, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path.pop(0)


class GeneratedOutputReview(unittest.TestCase):
    def tearDown(self):
        plt.close('all')

    def capture(self, action):
        figures = []
        def saved(fig, *args, **kwargs):
            if fig not in figures:
                figures.append(fig)
        with patch.object(Figure, 'savefig', saved), patch.object(plt, 'close'):
            action()
        for fig in figures:
            fig.canvas.draw()
        return figures

    def test_bubble_size_symbols_are_separate_and_proportional(self):
        m = load_module('01_bubble_scatter', 'bubble_chart')
        raw = pd.read_csv(ROOT / 'ACS_Examples_Builder/examples/r/data/relationships.csv')
        data = m.prepare(m.standardize_input(raw), ['Florida', 'Georgia', 'Texas', 'Virginia'])
        fig = self.capture(lambda: m.draw_chart(data, Path('.')))[0]
        data_ax, key_ax = fig.axes
        self.assertFalse(data_ax.bbox.overlaps(key_ax.bbox))
        circles = []
        for collection in key_ax.collections:
            center = collection.get_offset_transform().transform(collection.get_offsets())[0]
            radius = np.sqrt(collection.get_sizes()[0]) / 2 * fig.dpi / 72
            circles.append((center, radius))
            self.assertGreater(center[1] - radius, 0)
            self.assertLess(center[1] + radius, fig.bbox.height)
        for (a, ra), (b, rb) in zip(circles, circles[1:]):
            self.assertGreater(np.linalg.norm(a - b), ra + rb)
        areas = data_ax.collections[0].get_sizes()
        population = data.sort_values('total_population', ascending=False).total_population
        np.testing.assert_allclose(areas / areas.max(), population / population.max())

    def test_size_key_also_fits_a_small_population_selection(self):
        m = load_module('01_bubble_scatter', 'bubble_chart')
        raw = pd.read_csv(ROOT / 'ACS_Examples_Builder/examples/r/data/relationships.csv')
        data = m.prepare(m.standardize_input(raw), ['Florida'])
        data['total_population'] = 650_000  # Synthetic scale regression, not Census evidence.
        fig = self.capture(lambda: m.draw_chart(data, Path('.')))[0]
        key_ax = fig.axes[1]
        circles = []
        for c in key_ax.collections:
            center = c.get_offset_transform().transform(c.get_offsets())[0]
            radius = np.sqrt(c.get_sizes()[0]) / 2 * fig.dpi / 72
            circles.append((center, radius))
        for (a, ra), (b, rb) in zip(circles, circles[1:]):
            self.assertGreater(np.linalg.norm(a-b), ra+rb)

    def assert_legend_and_footer_clear(self, fig):
        ax = fig.axes[0]
        renderer = fig.canvas.get_renderer()
        legend = ax.get_legend().get_window_extent(renderer)
        self.assertGreater(legend.y0, ax.bbox.y1)
        self.assertLess(legend.y1, fig._suptitle.get_window_extent(renderer).y0)
        footer = fig.texts[-1].get_window_extent(renderer)
        xlabel = ax.xaxis.label.get_window_extent(renderer)
        self.assertLess(footer.y1, xlabel.y0)
        self.assertGreaterEqual(footer.x0, 0)
        self.assertLessEqual(footer.x1, fig.bbox.width)

    def test_nested_legend_does_not_cover_bars(self):
        m = load_module('03_components', 'nested_categories')
        with tempfile.TemporaryDirectory() as out:
            figs = self.capture(lambda: m.run(
                source='csv', input_file=ROOT / 'ACS_Examples_Builder/examples/r/data/nested_categories.csv',
                output_dir=out, states=['Florida', 'Georgia']))
        self.assert_legend_and_footer_clear(figs[0])

    def test_stacked_legend_footer_and_common_scale(self):
        m = load_module('02_time_series', 'stacked_area')
        data = pd.read_csv(ROOT / 'assets/examples/stacked_area/stacked_area_acs_data.csv')
        with tempfile.TemporaryDirectory() as out:
            figs = self.capture(lambda: [m.draw_and_save(data, state, Path(out))
                                       for state in ['Florida', 'Georgia']])
        for fig in figs:
            self.assert_legend_and_footer_clear(fig)
        self.assertEqual(figs[0].axes[0].get_ylim(), figs[1].axes[0].get_ylim())
        self.assertGreater(figs[0].axes[0].get_ylim()[1], data.B01001_001E.max()/1e6)

    def test_api_and_local_execution_metadata_agree_with_input_mode(self):
        raw = pd.read_csv(ROOT / 'ACS_Examples_Builder/examples/r/data/relationships.csv')
        for name in ['bubble_chart', 'scatter_plot']:
            m = load_module('01_bubble_scatter', name)
            for source in ['api', 'dataframe']:
                with self.subTest(chart=name, source=source), tempfile.TemporaryDirectory() as out:
                    # Exercise the API branch with a stubbed response, never a network request.
                    census = m.standardize_input(raw)
                    with patch.object(m, 'fetch_data', return_value=census), patch.object(m, 'draw_chart'):
                        m.run(source=source, dataframe=raw, states=['Florida', 'Georgia'],
                              output_dir=out, api_key='synthetic-test-value')
                    meta = json.loads(next(Path(out).glob('*manifest.json')).read_text())
                    self.assertEqual(meta['api_used'], source == 'api')
                    self.assertEqual(meta['live_census_api_execution'],
                                     'completed in this execution' if source == 'api'
                                     else 'not requested (local input)')
                    self.assertEqual(meta['manual_accessibility_verification'], 'NOT PERFORMED')


if __name__ == '__main__':
    unittest.main()
