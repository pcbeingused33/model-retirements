import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import parse_gemini  # noqa: E402

EXPECTED = [(
    "Gemini 4 models",
    ["Model", "Shutdown date", "Recommended replacement"],
    [["`gemini-a`", "No shutdown date announced", ""],
     ["`gemini-b`", "March 3, 2027", "[`gemini-a`](/docs/a)"]],
)]

HTML = """## Gemini 4 models {#gemini-4-models}

<table>
<thead>
<tr>
<th>

Model

</th>
<th>

Shutdown date

</th>
<th>

Recommended replacement

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

`gemini-a`

</th>
<th>

No shutdown date announced

</th>
<th></th>
</tr>
<tr>
<td>

`gemini-b`

</td>
<td>

March 3, 2027

</td>
<td>

[`gemini-a`](/docs/a)

</td>
</tr>
</tbody>
</table>
"""

MARKDOC = """## Gemini 4 models {% #gemini-4-models %}

{% table %}
* Model
* Shutdown date
* Recommended replacement
---
* `gemini-a`
* No shutdown date announced
*
---
* `gemini-b`
* March 3, 2027
* [`gemini-a`](/docs/a)
{% /table %}
"""


class TablesTest(unittest.TestCase):
    def test_html_table(self):
        self.assertEqual(list(parse_gemini.tables(HTML)), EXPECTED)

    def test_markdoc_table(self):
        self.assertEqual(list(parse_gemini.tables(MARKDOC)), EXPECTED)

    def test_model_ids(self):
        self.assertEqual(parse_gemini.model_ids("`a-1` (`v1beta`)"), ["a-1"])
        self.assertEqual(parse_gemini.model_ids("`a-1`, `b-2`"), ["a-1", "b-2"])


if __name__ == "__main__":
    unittest.main()
