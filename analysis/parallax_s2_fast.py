"""Run the immutable S2 supplement with the verified stock-scorer bootstrap adapter.

Arguments: analysis/parallax_s2_selected.py's. Existing fitted geometry caches
and their configuration remain unchanged; the scorer adapter gets a separate
source-hashed evaluation_recipe.json beside each model's run record.
"""
import json
from pathlib import Path

import parallax_s2_selected as pipeline

ORIGINAL = pipeline.execute


def execute(args, env, log):
    if args[0] == 'eval/localization.py':
        out = Path(env['FF3D_ROOT']) / 'outputs' / env['FF3D_OUTPUT_SET']
        source = ['eval/localization.py', 'eval/metrics.py', 'analysis/parallax_bootstrap.py',
                  'analysis/parallax_s2_eval.py', 'analysis/parallax_s2_fast.py']
        recipe = {'rule': 'unchanged stock evaluation; exact E8 multiplicity bootstrap for recall/finite median',
                  'source_sha256': {f: pipeline.digest(pipeline.ROOT / f) for f in source},
                  'geometry_configuration_sha256': pipeline.digest(out / 's12/configuration.json'),
                  'control': str(pipeline.P / 'runs/s12/s2_eval_control.json'),
                  'stock_arguments': list(args[1:])}
        path = out / 's12/evaluation_recipe.json'
        if path.exists():
            old = json.loads(path.read_text())
            assert old['source_sha256'] == recipe['source_sha256']
            recipe['all_stock_argument_lists'] = old['all_stock_argument_lists']
        else:
            recipe['all_stock_argument_lists'] = []
        if list(args[1:]) not in recipe['all_stock_argument_lists']:
            recipe['all_stock_argument_lists'].append(list(args[1:]))
        pipeline.save(path, recipe)
        args = ['analysis/parallax_s2_eval.py', *args[1:]]
    return ORIGINAL(args, env, log)


if __name__ == '__main__':
    assert (pipeline.P / 'runs/s12/s2_eval_control.json').is_file(), 'stock-scoring control required'
    pipeline.execute = execute
    pipeline.main()
