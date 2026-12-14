"""The card must use the four nms_front cells, and fail before rendering on mismatch."""
import unittest

from q_rows_v9 import EXPECTED,parse_q


class QTests(unittest.TestCase):
    def fixture(self):
        text='Full unchanged front protocol:2887 frames/150 scenes;5767 cars,2143 pedestrians.\n'
        for name,method in (('PGD','pgd'),('FCOS3D','fcos3d')):
            for cls,n in (('car',5767),('pedestrian',2143)):
                text+=f'| {method}/raw | {cls} | {n} | 0.0 [0.0, 0.0]% | unused |\n'
                text+=f'| {method}/nms_front | {cls} | {n} | {EXPECTED[name][cls]}% | unused |\n'
        return text

    def test_exact_front_variant_and_printed_values(self):
        result=parse_q(self.fixture());self.assertEqual(result['rows'],EXPECTED)
        self.assertEqual(len(result['checks']),4)

    def test_mismatch_rejected(self):
        with self.assertRaises(ValueError):parse_q(self.fixture().replace('72.7 [69.5','72.6 [69.5'))


if __name__=='__main__':unittest.main()
