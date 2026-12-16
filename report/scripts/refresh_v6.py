"""Offline v6 rebuild: pinned rows, numbers/tables/plots, exact prose and number review.

Optional --sync-media replaces the pinned copies with the supplied compact S13 files.
No experiment, model fitting or result-tip refresh is performed.
"""
import argparse
import subprocess
import sys
import shutil
from pathlib import Path
import pull_numbers as p
import rescore_v6_baselines as rows
import summarize_v6_shared_rows as shared
import summarize_cdf
import setup_v6,import_v6_prose,plot_v6,check_prose_numbers,apply_v6_planner,check_v65_facts,check_v66_facts,check_v67_facts

def main():
 args=argparse.ArgumentParser(description=__doc__);args.add_argument('--sync-media',action='store_true');args.add_argument('--prose',type=Path,help='explicit replacement planner body; otherwise replay the committed snapshot');args.add_argument('--planner-dir',type=Path,help='explicit directory containing all three replacement planner files');args=args.parse_args()
 if args.planner_dir:
  for source,dest in [('captions_v6.tex','planner_captions.tex'),('appendix_v6.tex','planner_appendix.tex')]:shutil.copy2(args.planner_dir/source,p.ROOT/'v6'/dest)
  args.prose=args.planner_dir/'main_text_v6.tex'
 if args.sync_media:
  from sync_v6_media import sync
  sync()
 rows.rescore()
 shared.summarize()
 summarize_cdf.main()
 subprocess.run([sys.executable,str(p.ROOT/'scripts/pull_numbers.py'),'--tables-only'],check=True)
 setup_v6.setup();import_v6_prose.main(args.prose or p.ROOT/'v6/planner_source.tex');apply_v6_planner.apply();plot_v6.render()
 check_prose_numbers.run(p.ROOT/'v6/planner_source.tex',check_prose_numbers.REVIEW/'number_check.md')
 check_v65_facts.run()
 check_v67_facts.run()
if __name__=='__main__':main()
