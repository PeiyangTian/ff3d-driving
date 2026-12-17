"""Render accepted aggregate records while keeping the three protocols distinct."""
import argparse
import json
from pathlib import Path


def render(records):
    if records.get('detector_front_reference')!='nms_front' or records.get('headline_check') is not True:
        raise ValueError('Current headline records must use the checked nms_front detector protocol')
    headings={'tab:main':'Oracle masks: objects located within 2 m (%)',
              'tab:e2e':'Front camera: standard detector suppression, AP@2 (%)',
              'tab:surround':'Official six-camera protocol: AP@2 (%)'}
    result=[]
    for label,heading in headings.items():
        rows=records['sections'][label]
        if not rows:raise ValueError('Missing protocol panel: '+label)
        if label=='tab:e2e' and any('/raw' in row['method'] for row in rows):
            raise ValueError('Raw detector outputs are not current headline references')
        result.extend(['## '+heading,'','| Method | Cars | Pedestrians |','|---|---|---|'])
        result.extend(f"| {r['method']} | {r['cars']} | {r['pedestrians']} |" for r in rows)
        result.append('')
    return '\n'.join(result)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--records',type=Path,default=Path(__file__).resolve().parents[1]/'docs/results/headline.json')
    args=parser.parse_args()
    if not args.records.is_file():parser.error('Aggregate records are outside the source-only ZIP; use the public checkout or provide --records')
    print(render(json.loads(args.records.read_text(encoding='utf8'))))


if __name__=='__main__':main()
