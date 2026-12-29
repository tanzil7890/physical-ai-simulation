from decimal import Decimal as D
import unittest
import study


class StudyChecks(unittest.TestCase):
    def setUp(self):
        self.data = study.read_rates()

    def test_snapshot(self):
        self.assertEqual(len(self.data), 9)
        self.assertEqual(sum(map(len, self.data.values())), 42)
        full = list(study.evaluate(self.data, 2, 'sim'))
        self.assertEqual(study.summarize(full), {'tasks':9, 'slots':18, 'retained':8,
                         'mean_gap_pp':D('0.14'), 'worst_gap_pp':D('1.3')})
        self.assertEqual([r['task'] for r in full if not r['retained']], ['pick_coke_can'])
        self.assertEqual(study.summarize(list(study.evaluate(self.data, 2, 'history')))['retained'],7)

    def test_no_target_hardware_leakage(self):
        import copy
        for task in self.data:
            mutated = copy.deepcopy(self.data)
            for policy, (s, a) in self.data[task].items():
                mutated[task][policy] = (s, 1-a)
            for method in ['sim','history']:
                for k in (1,2,3):
                    self.assertEqual(study.candidates(self.data, task, k, method),
                                     study.candidates(mutated, task, k, method))

    def test_gap_cannot_increase(self):
        for method in ['sim','history']:
            rows = [list(study.evaluate(self.data, k, method)) for k in [1,2,3]]
            for a,b,c in zip(*rows):
                self.assertGreaterEqual(a['gap_pp'],b['gap_pp'])
                self.assertGreaterEqual(b['gap_pp'],c['gap_pp'])

    def test_thresholds(self):
        self.assertEqual([study.needed(q) for q in [0,4,8,12,15,16,18]],
                         [75,100,150,300,1200,None,None])


if __name__=='__main__':
    unittest.main()
