"""Current headline rendering must reject the superseded raw-detector protocol."""
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'analysis'))
from headline_tables import render


def test_protocol_panels_remain_separate_and_raw_references_are_rejected():
    records=dict(detector_front_reference='nms_front',headline_check=True,sections={
        'tab:main':[dict(method='oracle example',cars='1.0 [0.5, 2.0]',pedestrians='2.0 [1.0, 3.0]')],
        'tab:e2e':[dict(method='PGD',cars='3.0 [2.0, 4.0]',pedestrians='4.0 [3.0, 5.0]')],
        'tab:surround':[dict(method='six-camera example',cars='5.0',pedestrians='6.0')]})
    text=render(records)
    assert text.index('Oracle masks')<text.index('Front camera')<text.index('Official six-camera')
    assert '| PGD | 3.0 [2.0, 4.0] | 4.0 [3.0, 5.0] |' in text
    for bad in ('raw','official'):
        records['detector_front_reference']=bad
        try:render(records)
        except ValueError:pass
        else:raise AssertionError('Wrong front-camera protocol accepted')
    records['detector_front_reference']='nms_front'
    records['sections']['tab:e2e'][0]['method']='PGD/raw'
    try:render(records)
    except ValueError:pass
    else:raise AssertionError('A raw row was accepted as a current headline')


if __name__=='__main__':
    test_protocol_panels_remain_separate_and_raw_references_are_rejected()
    print('Headline protocol separation and raw-reference rejection passed')
