#!/usr/bin/env python3
"""Source parity and bounded Markdown-reader checks. Fixtures only; no credentials."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'docs-publisher'))
import publisher as pub

PAGE = 'a' * 32
KEY = 'notion.guide.test'
PATH = 'skills/example/assets/definition.md'
BODY = '# Definition\n\n```yaml\nsource: direct\nretention: source-only\n```\n'

class Parity(unittest.TestCase):
    def test_equivalent_reader_requires_review_and_still_detects_changed_content(self):
        self.export()
        self.assertEqual(self.state(self.read(reader=pub.API_READER))[0], pub.UNVERIFIED_ORIGINAL)
        self.guide['original']['reader_equivalence'] = {pub.API_READER: {
            'canonical_revision': pub.revision(BODY), 'reviewed_in': 'fixture review'}}
        self.assertEqual(self.state(self.read(reader=pub.API_READER))[0], pub.REFUSED_NOTION)
        self.assertEqual(self.state(self.read(BODY.replace('direct','another'),reader=pub.API_READER))[0],pub.CONFLICT)
        self.guide['original']['reader_equivalence'][pub.API_READER]['canonical_revision'] = '0'*64
        self.assertEqual(self.state(self.read(reader=pub.API_READER))[0], pub.UNVERIFIED_ORIGINAL)

    def test_media_signatures_rotate_without_changing_the_stable_original(self):
        space='eeeeeeee-eeee-eeee-eeee-eeeeeeeeeeee';block='aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa';file='bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb'
        target=f'https://prod-files-secure.s3.us-west-2.amazonaws.com/{space}/{file}/diagram.html?X-Amz-Signature=FIRST#notion_record=block.{block}.{space}'
        stable=f'notion-file-block://{block}/{file}?space_id={space}&name=diagram.html'
        self.assertEqual(pub.stable_notion_media(f'<embed source="{target}" />'),f'<embed source="{stable}" />')
        self.assertEqual(pub.stable_notion_media(target),pub.stable_notion_media(target.replace('FIRST','SECOND')))
        self.assertNotEqual(pub.stable_notion_media(target),pub.stable_notion_media(target.replace(file,'cccccccc-cccc-cccc-cccc-cccccccccccc')))
        with self.assertRaises(pub.NotApplied):pub.stable_notion_media(target.replace('prod-files-secure.s3.us-west-2.amazonaws.com','example.invalid'))
        with self.assertRaises(pub.NotApplied):pub.stable_notion_media(target.replace('#notion_record=block.','#missing='))

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.path = self.root / PATH
        self.path.parent.mkdir(parents=True)
        self.path.write_text('# Installed asset\n\n```yaml\nold: value\n```\n\nKept prose.\n')
        self.manifest = copy.deepcopy(pub.load_manifest())
        self.guide = {'key': KEY, 'class': 'G', 'edition': 'guide', 'owner': 'notion',
            'source_paths': [], 'public_writer': 'notion-authored', 'notion': PAGE,
            'original': None, 'exports': [{'path': PATH, 'notion': {'fence': 'yaml'}, 'git': {'fence': 'yaml'}}]}
        self.manifest['artifacts'] = [self.guide]
        self.snapshot = pub.read_snapshot({'format': 1, 'reader': 'fixture',
            'read_at': '2026-11-19T20:00:00Z', 'pages': {PAGE: {'notion': PAGE, 'body': BODY}}}, self.manifest)

    def export(self, **kw):
        return pub.export_originals(self.root, self.manifest, self.snapshot, '0.34.0', **kw)

    def state(self, read=None):
        return pub.original_state(self.guide, pub.DirSource(self.root), read)

    def read(self, body=BODY, reader='fixture'):
        return {'body': body, 'revision': pub.revision(body), 'reader': reader}

    def test_export_preserves_other_regions_and_repeats_without_file_changes(self):
        _, changed = self.export()
        self.assertEqual(set(changed), {PATH, pub.frozen_path(KEY)})
        self.assertIn('Kept prose.', self.path.read_text())
        self.assertIn('retention: source-only', self.path.read_text())
        before = self.path.stat().st_mtime_ns
        self.assertEqual(self.export()[1], [])
        self.assertEqual(before, self.path.stat().st_mtime_ns)
        self.assertIn('read and unchanged', self.state(self.read())[1])

    def test_whole_file_export_can_create_its_declared_new_asset(self):
        self.path.unlink()
        self.guide['exports'][0]['git'] = None
        self.export(dry_run=True)
        self.assertFalse(self.path.exists())
        self.export()
        self.assertEqual(self.path.read_text(), 'source: direct\nretention: source-only\n')
        self.assertEqual(self.state(self.read())[0], pub.REFUSED_NOTION)

    def test_newer_original_conflicts_without_repairing_either_side(self):
        self.export()
        before = self.path.read_bytes()
        self.assertEqual(self.state(self.read(BODY.replace('source-only', 'changed')))[0], pub.CONFLICT)
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual((self.root / pub.frozen_path(KEY)).read_text(), BODY)

    def test_hand_edited_export_and_frozen_original_are_detected(self):
        self.export()
        self.path.write_text(self.path.read_text().replace('source-only', 'wrong'))
        self.assertEqual(self.state()[0], pub.CONFLICT)
        self.export()
        (self.root / pub.frozen_path(KEY)).write_text('unrelated edit')
        self.assertEqual(self.state()[0], pub.CONFLICT)

    def test_missing_source_and_unqualified_representation_never_claim_unchanged(self):
        self.export()
        outcome, detail = self.state({'error': 'not granted'})
        self.assertEqual(outcome, pub.UNREADABLE)
        outcome, detail = self.state(self.read(reader='another-representation'))
        self.assertEqual(outcome, pub.UNVERIFIED_ORIGINAL)
        self.assertIn('not comparable', detail)
        self.assertNotIn('read and unchanged', detail)

    def test_dry_run_and_selection_refusal_write_nothing(self):
        before = self.path.read_bytes()
        self.export(dry_run=True)
        self.assertIsNone(self.guide['original'])
        self.assertEqual(self.path.read_bytes(), before)
        self.guide['exports'].append({'path': PATH, 'notion': {'fence': 'missing'}, 'git': None})
        with self.assertRaises(pub.PublisherError): self.export()
        self.assertEqual(self.path.read_bytes(), before)
        self.assertFalse((self.root / pub.frozen_path(KEY)).exists())

    def test_original_conflict_stops_publication_before_any_write(self):
        from fixture_transport import FixtureTransport
        self.export()
        self.manifest['artifacts'].append({'key': 'test.working', 'class': 'W',
            'edition': 'main-working', 'owner': 'git', 'source_paths': ['README.md'],
            'public_writer': 'ci', 'adoption_state': 'adopted'})
        (self.root / 'README.md').write_text('Changed public page')
        remote = copy.deepcopy(self.snapshot)
        remote['pages'][KEY] = self.read(BODY.replace('source-only', 'changed'))
        transport = FixtureTransport()
        approved = self.manifest['editions']['released']['commit']
        with self.assertRaisesRegex(pub.PublisherError, 'guide original parity failed'):
            pub.publish(self.manifest, pub.DirSource(self.root), transport, 'test',
                        lambda tag: approved, allow_fixture=True, originals=remote)
        self.assertEqual(transport.rows, {})
        self.assertFalse(any(event[0] in ('upsert', 'status') for event in transport.log))

    def test_snapshot_identity_truncation_and_revision_are_checked(self):
        for patch in ({'notion': 'b' * 32}, {'truncated': True}, {'unknown_block_ids': ['block']},
                      {'revision': '0' * 64}, {'body': ''}):
            data = {'format': 1, 'reader': 'fixture', 'pages': {KEY: {'notion': PAGE, 'body': BODY, **patch}}}
            with self.subTest(patch=patch), self.assertRaises(pub.SetupError):
                pub.read_snapshot(data, self.manifest)

    def test_unread_or_differently_represented_original_blocks_publication_before_writes(self):
        from fixture_transport import FixtureTransport
        self.export()
        approved = self.manifest['editions']['released']['commit']
        foreign = copy.deepcopy(self.snapshot)
        foreign['reader'] = 'unqualified-api-format'
        for snapshot in (None, foreign):
            transport = FixtureTransport()
            with self.subTest(snapshot=bool(snapshot)), self.assertRaises(pub.PublisherError):
                pub.publish(self.manifest, pub.DirSource(self.root), transport, 'test',
                            lambda tag: approved, allow_fixture=True, originals=snapshot)
            self.assertEqual(transport.rows, {})
            self.assertFalse(any(event[0] in ('upsert', 'status') for event in transport.log))

    def test_release_binding_and_new_method_folder_require_an_explicit_mapping(self):
        self.assertTrue(pub.binding_problems(self.manifest, 'v0.34.0'))
        self.export()
        self.assertFalse(pub.binding_problems(self.manifest, 'v0.34.0'))
        self.assertTrue(pub.binding_problems(self.manifest, 'v0.35.0'))
        self.manifest['folders'] = {'skills/example/': {'page': KEY}}
        self.assertFalse(pub.folder_problems(self.manifest, [PATH]))
        self.assertTrue(pub.folder_problems(self.manifest, [PATH, 'skills/new/SKILL.md']))

class FolderPages(unittest.TestCase):
    def test_reader_source_cannot_lag_instructions_or_shared_resources(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location('guide_builder', ROOT / 'docs-publisher/build-guide.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        files = {'skills/example/SKILL.md': 'accepted instruction',
                 'skills/helper/index.md': 'accepted reference'}
        source = pub.DictSource(files)
        self.assertEqual(module.skill_source_drift(source, pub.DictSource(dict(files))), [])
        for path in files:
            changed = {**files, path: 'changed source'}
            self.assertEqual(module.skill_source_drift(pub.DictSource(changed), source), [path])
        added = 'skills/new/SKILL.md'
        self.assertEqual(module.skill_source_drift(pub.DictSource({**files, added: 'new'}), source), [added])

    def test_method_folders_point_to_their_public_skill_pages(self):
        manifest = pub.load_manifest()
        for artifact in manifest['artifacts']:
            if artifact['class'] == 'A' and artifact.get('notion'):
                folder = artifact['source_paths'][0]
                if artifact.get('folded_into') and not (ROOT / folder).exists():
                    # Folded after its release: the folder is gone, and the row awaits retirement at the next release.
                    self.assertNotIn(folder, manifest['folders'])
                    continue
                self.assertEqual(manifest['folders'][folder]['page'], artifact['key'])
        self.assertFalse(pub.folder_problems(manifest, pub.DirSource(ROOT).paths()))
        bad = copy.deepcopy(manifest)
        bad['folders']['skills/osm-prime/']['page'] = 'unbound-private-page'
        self.assertTrue(pub.folder_problems(bad, pub.DirSource(ROOT).paths()))


class IconDefaults(unittest.TestCase):
    def setUp(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location('icon_guide_builder', ROOT / 'docs-publisher/build-guide.py')
        self.builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.builder)
        self.body = ('| Place | Existing method icon |\n| --- | --- |\n' + ''.join(
            f'| {label} | [Icon](https://raw.githubusercontent.com/onlinesourdough/OSM-plugin/{"a" * 40}/assets/{role}.png) |\n'
            for label, role in self.builder.ICON_ROLES.items()))

    def fixture(self, body=None):
        body = self.body if body is None else body
        key = self.builder.ICON_GUIDE
        manifest = {'artifacts': [{'key': key, 'class': 'G', 'notion': PAGE, 'owner': 'notion',
                    'public_writer': 'notion-authored',
                    'original': {'notion': PAGE, 'revision': pub.revision(body), 'edition': 'fixture'}, 'exports': []}]}
        return manifest, pub.DictSource({pub.frozen_path(key): body})

    def test_exact_five_roles_and_provenance_are_deterministic(self):
        manifest, source = self.fixture()
        data = self.builder.icon_defaults(manifest, source)
        self.assertEqual(data, self.builder.icon_defaults(manifest, source))
        parsed = json.loads(data)
        self.assertEqual(set(parsed['icons']), {'root', 'knowledge', 'memory', 'skills', 'content'})
        self.assertEqual(parsed['source'], {'page': 'https://app.notion.com/p/' + PAGE,
                                         'revision': pub.revision(self.body)})
        self.assertTrue(parsed['generated'])

    def test_missing_duplicate_unknown_mutable_foreign_and_ambiguous_table_refused(self):
        line = next(row for row in self.body.splitlines(True) if row.startswith('| Memory |'))
        for bad in [self.body.replace(line, ''), self.body + line,
                    self.body.replace('| Memory |', '| Unknown |'),
                    self.body.replace('a' * 40, 'main'),
                    self.body.replace('raw.githubusercontent.com', 'example.invalid'),
                    self.body.replace('/assets/root.png', '/assets/../root.png'),
                    self.body + '\n' + self.body]:
            with self.subTest(body=bad), self.assertRaises(pub.SetupError):
                self.builder.icon_defaults(*self.fixture(bad))

    def test_stale_or_unbound_original_cannot_generate_defaults(self):
        manifest, source = self.fixture()
        for bound in [None, {'revision': '0' * 64, 'edition': 'fixture'}]:
            manifest['artifacts'][0]['original'] = bound
            with self.subTest(bound=bound), self.assertRaises(pub.SetupError):
                self.builder.icon_defaults(manifest, source)

    def test_optional_topic_examples_do_not_change_the_five_store_roles(self):
        examples = ('\n| Foundation topic example | Existing family icon |\n| --- | --- |\n' + ''.join(
            f'| {label} | [Icon](https://raw.githubusercontent.com/onlinesourdough/OSM-plugin/{"b" * 40}/assets/topic.png) |\n'
            for label in self.builder.FOUNDATION_ROLES))
        manifest, source = self.fixture(self.body + examples)
        core = json.loads(self.builder.icon_defaults(manifest, source))
        topics = json.loads(self.builder.foundation_icons(manifest, source))
        self.assertEqual(set(core['icons']), set(self.builder.ICON_ROLES.values()))
        self.assertEqual(set(topics['icons']), set(self.builder.FOUNDATION_ROLES.values()))
        self.assertEqual(core['source'], topics['source'])
        self.assertNotEqual(core['format'], topics['format'])
        for bad in [examples + examples, examples.replace('| About |', '| Unknown |'),
                    examples.replace('b' * 40, 'main'), examples.replace('| About |', '| Soul |')]:
            with self.subTest(table=bad), self.assertRaises(pub.SetupError):
                self.builder.foundation_icons(*self.fixture(self.body + bad))
        with self.assertRaises(pub.SetupError):
            self.builder.foundation_icons(*self.fixture())

    def test_ambiguous_or_wrong_original_identity_cannot_generate_defaults(self):
        for change in [lambda a: a.update(notion='b' * 32),
                       lambda a: a.update(owner='git'),
                       lambda a: a.update(public_writer='git'),
                       lambda a: a['original'].update(notion='b' * 32)]:
            manifest, source = self.fixture()
            change(manifest['artifacts'][0])
            with self.assertRaises(pub.SetupError):
                self.builder.icon_defaults(manifest, source)
        manifest, source = self.fixture()
        manifest['artifacts'].append(copy.deepcopy(manifest['artifacts'][0]))
        with self.assertRaises(pub.SetupError):
            self.builder.icon_defaults(manifest, source)

    def test_real_projection_matches_bound_guide_and_hand_edit_blocks_reader_before_git(self):
        from unittest.mock import patch
        manifest, source = pub.load_manifest(), pub.DirSource(ROOT)
        expected = self.builder.icon_defaults(manifest, source)
        self.assertEqual(source.files(self.builder.ICON_DEFAULTS), {self.builder.ICON_DEFAULTS: expected})
        original_files = source.files
        source.files = lambda path: ({path: b'{"icons":{}}\n'} if path == self.builder.ICON_DEFAULTS
                                     else original_files(path))
        with patch.object(pub, 'DirSource', return_value=source), \
                patch.object(pub, 'GitSource', side_effect=AssertionError('Git must not be read')):
            with self.assertRaisesRegex(pub.SetupError, 'Packaged icon defaults differ'):
                self.builder.build()

class MarkdownReader(unittest.TestCase):
    def read(self, **response):
        self.requests = []
        class Response:
            def __init__(self, value): self.value = value
            def __enter__(self): return self
            def __exit__(self, *args): pass
            def read(self): return json.dumps(self.value).encode()
        def opener(req, timeout=None):
            self.requests.append(req)
            if '/markdown?' in req.full_url:
                return Response({'object': 'page_markdown', 'markdown': BODY, 'truncated': False,
                                 'unknown_block_ids': [], **response})
            return Response({'properties': {'Name': {'type': 'title', 'title': [{'plain_text': 'Test'}]}}})
        transport = pub.NotionTransport(None, bound={}, env={pub.TOKEN_ENV: 'fixture-only'}, opener=opener)
        return transport.read_original(PAGE)

    def test_api_reader_uses_explicit_v2_and_reads_no_descendants(self):
        self.assertEqual(self.read()['body'], BODY)
        self.assertEqual(len(self.requests), 2)
        self.assertTrue(all(req.method == 'GET' for req in self.requests))
        self.assertTrue(self.requests[-1].full_url.endswith('/markdown?markdown_version=v2'))
        self.assertEqual(self.requests[-1].get_header('Notion-version'), '2026-03-11')

    def test_incomplete_api_content_is_refused(self):
        for fields in ({'truncated': True}, {'unknown_block_ids': ['unsupported']},
                       {'warnings': [{'code': 'unsupported'}]}, {'object': 'other'}):
            with self.subTest(fields=fields), self.assertRaises(pub.NotApplied): self.read(**fields)

if __name__ == '__main__':
    unittest.main()
