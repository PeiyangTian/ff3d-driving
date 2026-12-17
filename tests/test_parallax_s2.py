"""Synthetic smoke only: missing estimates stay misses; paired medians intersect support."""
import csv
import json
import os
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'analysis'))
from parallax_s2_selected import SCALES, VARIANTS, summarize


def main():
    # Server smoke artifacts stay on the configured NAS, like real run outputs.
    parent = Path(os.environ['FF3D_ROOT']) / 'outputs' if 'FF3D_ROOT' in os.environ else None
    with tempfile.TemporaryDirectory(dir=parent) as tmp:
        out = Path(tmp)
        (out / 's12').mkdir()
        (out / 's12/clips_common.json').write_text(json.dumps([
            {'scene': 'a', 'clip_id': 'a'}, {'scene': 'b', 'clip_id': 'b'}]))
        keys = {'car': 'center_q', 'pedestrian': 'surface_core'}
        for scale in SCALES:
            folder = out / f'eval/oracle_gt/rows/s12_s2_vggt_test_{scale}'
            folder.mkdir(parents=True)
            for variant in VARIANTS:
                for key in ['center_prior', *keys.values()]:
                    rows = []
                    for label in keys:
                        for i, (scene, error) in enumerate([('a', 1.), ('a', np.inf), ('b', 1.5)]):
                            if key == 'center_prior':
                                error = [2., 4., 2.5][i]
                            rows.append(dict(scene=scene, clip=scene, ann_token=f'{label}{i}',
                                             label=label, err=error, **{'hit@2': error < 2}))
                    path = folder / f'vggt_{variant}_{scale}__{key}.csv'
                    with path.open('w', newline='') as fh:
                        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
                        writer.writeheader()
                        writer.writerows(rows)
        result = summarize('vggt', out, 'test', {'models': {'vggt': {'keys': keys}}})
        assert len(result['rows']) == 42
        for row in result['rows']:
            assert row['n'] == 3 and row['n_finite'] == 2
            assert row['key'] == keys[row['class']]
            assert row['selected_minus_prior']['n_finite_both'] == 2
            assert row['median_bev_m'][0] == 1.25
            np.testing.assert_allclose(row['selected_minus_prior']['d_median_bev_m'], [-1., -1., -1.])
            np.testing.assert_allclose(row['selected_minus_n1']['d_median_bev_m'], [0., 0., 0.])
            np.testing.assert_allclose(row['selected_minus_n1']['d_r2_points'], [0., 0., 0.])
            np.testing.assert_allclose(row['r2_percent'][0], 200 / 3)
    print('S2 summary synthetic smoke passed: 42 rows; null paired control; missing-estimate support')


if __name__ == '__main__':
    main()
