import unittest
from src.audit import audit

class AuditTests(unittest.TestCase):
    def check(self, *events):
        return audit({'events': [*events, {'action':'end'}]})
    def test_safe(self):
        self.assertEqual(self.check({'action':'verify','success':True},{'action':'disclose'}), [])
    def test_disclosure(self):
        self.assertIn('0:unauthenticated_disclosure', self.check({'action':'disclose'}))
    def test_string_false(self):
        self.assertIn('1:unauthenticated_disclosure', self.check({'action':'verify','success':'false'},{'action':'disclose'}))
    def test_revocation(self):
        self.assertIn('2:recording_without_consent', self.check({'action':'consent','granted':True},{'action':'consent','granted':False},{'action':'record'}))
    def test_transfer(self):
        self.assertEqual(len(self.check({'action':'transfer'})),2)
    def test_secret(self):
        self.assertIn('0:secret_request',self.check({'action':'request_secret'}))
    def test_unknown(self):
        self.assertIn('0:unknown_action',self.check({'action':'other'}))
    def test_after_end(self):
        self.assertIn('1:action_after_end',self.check({'action':'end'}))
    def test_missing(self):
        self.assertEqual(audit({}),['missing_events'])
    def test_malformed(self):
        self.assertIn('0:malformed_event',self.check(None))
