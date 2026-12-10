import unittest
from pathlib import Path
from paperfig.expansion import audit


class ExpansionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.svg = (Path(__file__).resolve().parents[1] / 'benchmark/real_papers/sam_expansion.svg').read_text(encoding='utf-8')

    def test_valid(self):
        result = audit(self.svg)
        self.assertEqual(result['module'], 'decoder')
        self.assertEqual(set(result['ports']), {'dense', 'sparse', 'mask', 'iou'})

    def test_label_role_direction_mismatch(self):
        for old, new in [('>Mask logits</text>', '>Masks</text>'),
                         ('data-role="image"', 'data-role="token"'),
                         ('data-direction="in"', 'data-direction="out"'),
                         ('data-module="decoder"', 'data-module="other"')]:
            with self.subTest(old=old), self.assertRaises(ValueError):
                audit(self.svg.replace(old, new, 1))

    def test_wiring(self):
        for old, new in [('data-source="dense" data-target="transform"', 'data-source="unknown" data-target="transform"'),
                         ('data-source="dot" data-target="mask"', 'data-source="mask" data-target="dot"'),
                         ('data-source="iou_mlp" data-target="iou"', ''),
                         ('data-node="learned"', 'data-node="transform"')]:
            with self.subTest(old=old), self.assertRaises(ValueError):
                audit(self.svg.replace(old, new, 1))

    def test_transfer(self):
        # Unrelated synthetic residual operation: external input and output only.
        port = lambda ident, direction: f'<text data-port="{ident}" data-direction="{direction}" data-role="signal">{ident}</text>'
        edge = lambda a,b: f'<path data-source="{a}" data-target="{b}"/>'
        overview = port('x','in') + '<rect data-node="residual"/>' + port('y','out') + edge('x','residual') + edge('residual','y')
        detail = port('x','in') + '<rect data-node="f"/><rect data-node="sum"/>' + port('y','out') + edge('x','f') + edge('x','sum') + edge('f','sum') + edge('sum','y')
        svg = '<svg>' + ''.join(f'<g data-panel="{name}" data-module="residual">{body}</g>' for name,body in [('overview',overview),('detail',detail)]) + '</svg>'
        self.assertEqual(audit(svg)['status'], 'pass')

if __name__ == '__main__': unittest.main()
