#!/usr/bin/env python3
"""Regression tests for the structural verifier, not tests of profile quality."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from verify_profile import verify

README_TEXT = """# Noor

A small text utility. Try [the demo](demo.txt).

![A terminal window showing the utility output](shot.svg)
"""

PLAN_TEXT = """# Plan

## Evidence ledger

| Claim | Evidence and level | Boundary |
|---|---|---|
| Ships a text utility | Repository README, owner-stated | Not run |
"""


class PackageCase(unittest.TestCase):
    """Builds a small clean package that each test can spoil one way."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.write('PROFILE-README.md', README_TEXT)
        self.write('PROFILE-PLAN.md', PLAN_TEXT)
        self.write('demo.txt', 'example output\n')
        self.write('shot.svg', '<svg xmlns="http://www.w3.org/2000/svg"/>\n')

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')

    def readme(self, text):
        self.write('PROFILE-README.md', text)

    def plan(self, text):
        self.write('PROFILE-PLAN.md', text)

    def result(self, root=None):
        return verify(root or self.root)

    def messages(self):
        return '\n'.join(item['message'] for item in self.result()['findings'])

    def checks(self):
        return {item['check'] for item in self.result()['findings']}


class PackageTests(PackageCase):
    def test_clean_package_passes(self):
        result = self.result()
        self.assertTrue(result['passed'], result['findings'])
        self.assertEqual(result['counts'], {'error': 0, 'warning': 0})

    def test_missing_plan(self):
        (self.root / 'PROFILE-PLAN.md').unlink()
        self.assertFalse(self.result()['passed'])
        self.assertIn('PROFILE-PLAN.md is missing', self.messages())

    def test_missing_readme(self):
        (self.root / 'PROFILE-README.md').unlink()
        self.assertFalse(self.result()['passed'])
        self.assertIn('PROFILE-README.md is missing', self.messages())

    def test_empty_readme(self):
        self.readme('   \n')
        self.assertFalse(self.result()['passed'])
        self.assertIn('PROFILE-README.md is empty', self.messages())

    def test_scope_does_not_claim_fact_checking(self):
        self.assertIn('facts', self.result()['scope'])


class LinkTests(PackageCase):
    def test_broken_relative_link(self):
        self.readme('# Noor\n\nSee [the guide](docs/guide.md).\n')
        result = self.result()
        self.assertFalse(result['passed'])
        self.assertIn('relative link target not found: docs/guide.md',
                      self.messages())

    def test_broken_relative_image(self):
        self.readme('# Noor\n\n![A chart](missing.svg)\n')
        self.assertIn('relative image target not found: missing.svg',
                      self.messages())

    def test_existing_relative_link_passes(self):
        self.write('docs/guide.md', '# Guide\n')
        self.readme('# Noor\n\nSee [the guide](docs/guide.md).\n')
        self.assertTrue(self.result()['passed'], self.messages())

    def test_external_links_are_not_fetched(self):
        self.readme('# Noor\n\n[GitHub](https://github.com/noor) and '
                    '[mail](mailto:noor@example.com).\n')
        self.assertTrue(self.result()['passed'], self.messages())

    def test_anchor_only_link_is_skipped(self):
        self.readme('# Noor\n\n[Jump](#usage)\n')
        self.assertTrue(self.result()['passed'], self.messages())

    def test_reference_style_link_resolves(self):
        self.readme('# Noor\n\nSee [the demo][demo].\n\n[demo]: demo.txt\n')
        self.assertTrue(self.result()['passed'], self.messages())

    def test_undefined_reference_is_reported(self):
        self.readme('# Noor\n\nSee [the demo][nowhere].\n')
        self.assertIn('reference link has no definition: [nowhere]',
                      self.messages())

    def test_link_inside_fenced_block_is_ignored(self):
        self.readme('# Noor\n\n```markdown\n[broken](not-there.md)\n```\n')
        self.assertTrue(self.result()['passed'], self.messages())

    def test_root_relative_path_warns(self):
        self.readme('# Noor\n\n[demo](/demo.txt)\n')
        self.assertIn('root-relative path does not resolve on GitHub: /demo.txt',
                      self.messages())

    def test_link_outside_the_package_is_reported(self):
        package = self.root / 'out'
        package.mkdir()
        (package / 'PROFILE-README.md').write_text(
            '# Noor\n\n[escape](../outside.txt)\n', encoding='utf-8')
        (package / 'PROFILE-PLAN.md').write_text(PLAN_TEXT, encoding='utf-8')
        (self.root / 'outside.txt').write_text('x', encoding='utf-8')
        messages = '\n'.join(
            item['message'] for item in verify(package)['findings'])
        self.assertIn('resolves outside the package: ../outside.txt', messages)

    def test_line_number_is_reported(self):
        self.readme('# Noor\n\nText.\n\n[broken](gone.md)\n')
        item = [f for f in self.result()['findings'] if f['check'] == 'links'][0]
        self.assertEqual(item['line'], 5)


class AltTextTests(PackageCase):
    def test_markdown_image_without_alt(self):
        self.readme('# Noor\n\n![](shot.svg)\n')
        self.assertIn('image has empty alt text', self.messages())

    def test_html_image_without_alt_attribute(self):
        self.readme('# Noor\n\n<img src="shot.svg">\n')
        self.assertIn('html image has no alt attribute', self.messages())

    def test_html_image_with_empty_alt(self):
        self.readme('# Noor\n\n<img src="shot.svg" alt="">\n')
        self.assertIn('html image has empty alt text', self.messages())

    def test_html_image_with_alt_passes(self):
        self.readme('# Noor\n\n<img src="shot.svg" alt="Terminal output">\n')
        self.assertTrue(self.result()['passed'], self.messages())


class ClaimTests(PackageCase):
    def test_production_ready_is_flagged(self):
        self.readme('# Noor\n\nProduction-ready since 2024.\n')
        self.assertIn('unverified claim "Production-ready"', self.messages())

    def test_numeric_star_claim_is_flagged(self):
        self.readme('# Noor\n\nUsed by 12k developers and 400 stars.\n')
        self.assertIn('unverified claim', self.messages())

    def test_guarantee_is_flagged(self):
        self.readme('# Noor\n\nWe guarantee accurate output.\n')
        self.assertIn('unverified claim "guarantee"', self.messages())

    def test_negated_guarantee_is_not_flagged(self):
        self.readme('# Noor\n\nNo guarantees are made about uptime.\n')
        self.assertTrue(self.result()['passed'], self.messages())

    def test_claims_are_counted(self):
        self.readme('# Noor\n\nProduction-ready and best in class.\n')
        self.assertEqual(self.result()['stats']['claims'], 2)

    def test_claim_inside_code_block_is_ignored(self):
        self.readme('# Noor\n\n```text\nproduction-ready\n```\n')
        self.assertTrue(self.result()['passed'], self.messages())

    def test_claims_in_plan_copy_are_flagged(self):
        self.plan(PLAN_TEXT + '\n## Bio\n\nProduction-ready engineer.\n')
        self.assertIn('unverified claim', self.messages())


class WidgetTests(PackageCase):
    BADGE = '![Build status](https://img.shields.io/badge/build-passing-green)'

    def test_single_widget_with_plan_note_passes(self):
        self.readme(f'# Noor\n\n{self.BADGE}\n')
        self.plan(PLAN_TEXT + '\nOne badge from shields.io for build status, '
                              'kept because the workflow is public.\n')
        self.assertTrue(self.result()['passed'], self.messages())

    def test_single_widget_without_plan_note_warns(self):
        self.readme(f'# Noor\n\n{self.BADGE}\n')
        self.assertIn('is not named in PROFILE-PLAN.md', self.messages())

    def test_two_widgets_warn_about_density(self):
        second = '![Stars](https://github-readme-stats.vercel.app/api?user=noor)'
        self.readme(f'# Noor\n\n{self.BADGE}\n\n{second}\n')
        self.plan(PLAN_TEXT + '\nshields.io and github-readme-stats.\n')
        messages = self.messages()
        self.assertIn('2 third-party widgets', messages)
        self.assertEqual(self.result()['stats']['widgets'], 2)

    def test_plain_image_is_not_a_widget(self):
        self.assertEqual(self.result()['stats']['widgets'], 0)


class LedgerTests(PackageCase):
    def test_missing_ledger(self):
        self.plan('# Plan\n\n## Positioning\n\nText.\n')
        self.assertIn('no evidence ledger section', self.messages())

    def test_ledger_row_without_level(self):
        self.plan('# Plan\n\n## Evidence ledger\n\n'
                  '| Claim | Evidence |\n|---|---|\n'
                  '| Ships a utility | Repository README |\n')
        self.assertIn('ledger row has no evidence level', self.messages())

    def test_ledger_accepts_all_three_levels(self):
        self.plan('# Plan\n\n## Evidence ledger\n\n'
                  '| Claim | Evidence and level |\n|---|---|\n'
                  '| Ships a utility | README, observed |\n'
                  '| Runs on Windows | Owner, owner-stated |\n'
                  '| Fast on large files | Marketing, unverified |\n')
        result = self.result()
        self.assertEqual(result['stats']['ledger_rows'], 3)
        self.assertTrue(result['passed'], result['findings'])

    def test_bullet_ledger_rows_are_accepted(self):
        self.plan('# Plan\n\n## Evidence ledger\n\n'
                  '- Ships a utility — observed — file read on 2026-12-27\n')
        self.assertTrue(self.result()['passed'], self.messages())

    def test_source_list_after_the_table_is_not_a_claim_row(self):
        self.plan('# Plan\n\n## Evidence ledger\n\n'
                  '| Claim | Evidence and level |\n|---|---|\n'
                  '| Ships a utility | observed |\n\n'
                  'Sources checked on 2026-12-27:\n\n'
                  '- https://github.com/noor/diffpeek\n'
                  '- `demo.md` read in this fixture.\n')
        result = self.result()
        self.assertEqual(result['stats']['ledger_rows'], 1)
        self.assertTrue(result['passed'], result['findings'])

    def test_bullet_ledger_row_without_level(self):
        self.plan('# Plan\n\n## Evidence ledger\n\n'
                  '- Ships a utility, file read on 2026-12-27\n')
        self.assertIn('ledger row has no evidence level', self.messages())

    def test_empty_ledger_is_reported(self):
        self.plan('# Plan\n\n## Evidence ledger\n\n## Next\n\nText.\n')
        self.assertIn('evidence ledger has no claim rows', self.messages())

    def test_ledger_stops_at_the_next_section(self):
        self.plan('# Plan\n\n## Evidence ledger\n\n'
                  '| Claim | Evidence |\n|---|---|\n'
                  '| Ships a utility | observed |\n\n'
                  '## Missing proof\n\n- no level needed here\n')
        self.assertTrue(self.result()['passed'], self.messages())


class FrontmatterTests(PackageCase):
    def test_valid_frontmatter_passes(self):
        self.readme('---\ntitle: Noor\n---\n\n# Noor\n\nA utility.\n')
        self.assertTrue(self.result()['passed'], self.messages())

    def test_unterminated_frontmatter(self):
        self.readme('---\ntitle: Noor\n\n# Noor\n')
        self.assertIn('frontmatter has no closing --- line', self.messages())

    def test_duplicate_key(self):
        self.readme('---\ntitle: Noor\ntitle: Other\n---\n\n# Noor\n')
        self.assertIn('duplicate frontmatter key: title', self.messages())

    def test_non_pair_line(self):
        self.readme('---\njust words\n---\n\n# Noor\n')
        self.assertIn('frontmatter line is not a key: value pair',
                      self.messages())

    def test_readme_without_frontmatter_is_fine(self):
        self.assertTrue(self.result()['passed'], self.messages())


class CliTests(PackageCase):
    def setUp(self):
        super().setUp()
        self.script = Path(__file__).resolve().parents[1] / 'scripts' / 'verify_profile.py'

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(self.script), *map(str, args)],
                              capture_output=True, text=True)

    def test_clean_package_exits_zero(self):
        result = self.run_cli(self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('passed:', result.stdout)

    def test_findings_exit_one(self):
        self.readme('# Noor\n\n[broken](gone.md)\n')
        result = self.run_cli(self.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn('PROFILE-README.md:3: error:', result.stdout)

    def test_missing_directory_exits_two(self):
        result = self.run_cli(self.root / 'no-such-folder')
        self.assertEqual(result.returncode, 2)
        self.assertIn('no such file or directory', result.stderr)
        self.assertNotIn('missing', result.stdout)

    def test_file_instead_of_directory_exits_two(self):
        result = self.run_cli(self.root / 'PROFILE-README.md')
        self.assertEqual(result.returncode, 2)
        self.assertIn('not a directory', result.stderr)

    def test_json_output(self):
        result = self.run_cli(self.root, '--json')
        payload = json.loads(result.stdout)
        self.assertTrue(payload['passed'])
        self.assertIn('findings', payload)
        self.assertEqual(payload['stats']['files'], 2)


class FixtureTests(unittest.TestCase):
    def test_repository_fixture_passes(self):
        fixture = Path(__file__).resolve().parent / 'fixtures' / 'verify' / 'clean'
        result = verify(fixture)
        self.assertTrue(result['passed'], result['findings'])
        self.assertEqual(result['stats']['ledger_rows'], 2)


if __name__ == '__main__':
    unittest.main(verbosity=2)
