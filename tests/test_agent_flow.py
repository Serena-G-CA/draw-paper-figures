import unittest
from pathlib import Path
from paperfig.agent_flow import audit


class AgentFlowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.svg = (Path(__file__).resolve().parents[1] / 'benchmark/real_papers/voyager_loop.svg').read_text(encoding='utf-8')

    def test_valid(self):
        self.assertEqual(audit(self.svg)['writes'], [('commit', 'library')])

    def test_bad_paths(self):
        for old, new in [
            ('data-target="retry" data-kind="control" data-event="fail"', 'data-target="commit" data-kind="control" data-event="fail"'),
            ('data-source="execute" data-target="verify"', 'data-source="execute" data-target="commit"'),
            ('data-effect="write"', 'data-effect="none"'),
            ('data-kind="read"', 'data-kind="feedback"'),
            ('data-kind="query"', 'data-kind="read"'),
            ('data-event="pass"', 'data-event="flow"'),
            ('data-source="verify" data-target="commit" data-kind="control"', 'data-source="retry" data-target="commit" data-kind="control"'),
            ('data-start="true"', 'data-start="false"'),
        ]:
            with self.subTest(old=old), self.assertRaises(ValueError):
                audit(self.svg.replace(old, new, 1))

    def test_reset_after_success(self):
        extra = ('<rect data-step="new_draft" data-effect="reset"/>'
                 '<path data-source="commit" data-target="new_draft" data-kind="control"/>'
                 '<path data-source="new_draft" data-target="commit" data-kind="control"/>')
        with self.assertRaisesRegex(ValueError, 'unverified write'):
            audit(self.svg.replace('</svg>', extra + '</svg>'))

    def test_transfer(self):
        # Unrelated synthetic review-and-publish loop; no Voyager names required.
        rename = {'curriculum':'request', 'generate':'draft', 'execute':'test', 'verify':'review', 'retry':'repair', 'commit':'publish', 'library':'archive'}
        svg = self.svg
        for old, new in rename.items():
            svg = svg.replace('="'+old+'"', '="'+new+'"')
        self.assertEqual(audit(svg)['writes'], [('publish', 'archive')])


if __name__ == '__main__':
    unittest.main()
