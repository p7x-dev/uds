import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class RuntimeTest(unittest.TestCase):
    def test_local_session(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            server = Path(__file__).with_name('demo_server.py').resolve()
            config = root / 'config.json'
            config.write_text(json.dumps({'servers': {'test': {
                'command': sys.executable, 'args': [str(server)]
            }}}))
            client = Path(__file__).with_name('debug_runtime.py')

            def run(*args, expected=0):
                result = subprocess.run(
                    [sys.executable, client, '--state', root, '--config', config,
                     '--server', 'test', *args],
                    capture_output=True, text=True, timeout=30)
                self.assertEqual(result.returncode, expected, result.stderr)
                if expected == 0:
                    return json.loads(result.stdout)

            self.assertTrue(run('doctor')['ok'])
            self.assertEqual({t['name'] for t in run('list')}, {'echo', 'fail'})
            response = run('call', 'echo', '{"value":"private sample"}')
            self.assertEqual(response['content'][0]['text'], 'private sample')
            run('call', 'fail', expected=1)
            self.assertEqual(run('stats')['calls'], 3)
            self.assertEqual(len(run('--limit', '2', 'history')), 2)
            self.assertEqual([r['tool'] for r in run('--failed', 'history')], ['fail'])
            self.assertNotIn('private sample', (root / 'runtime.jsonl').read_text())
