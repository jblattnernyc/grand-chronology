#!/usr/bin/env python3
import unittest,csv,json,re
from pathlib import Path
import audit
from finalize import numeric_disposition
S='10/24/2026, 1:00:00 PM'
def msg(role,text):return f'## {role}:\n\n{S}\n\n{text}\n\n'
class AuditTests(unittest.TestCase):
 def test_actual_format(self):
  x=audit.parse(msg('Prompt','What is music?')+msg('Response','Answer.'));self.assertEqual([m['role'] for m in x],['user','assistant'])
 def test_fenced_roles(self):
  s=msg('Prompt','What is x?')+msg('Response','```markdown\n'+msg('Prompt','Fake question')+'```\nActual ending.')
  self.assertEqual(len(audit.parse(s)),2)
 def test_quoted_heading(self):
  self.assertEqual(len(audit.parse(msg('Response','> ## Prompt:\n> '+S+'\n> Quotation.'))),1)
 def test_template_is_content(self):
  self.assertEqual(len(audit.parse(msg('Response','## Prompt:\n\nWhat is x?\n1. What is x?\n2. Explain x.'))),1)
 def test_fractions(self):
  s='Books measure 4 3/16 × 6 7/8 inches.'
  for m in audit.NUM.finditer(s):self.assertEqual(numeric_disposition({'exact_line':s,'column':m.start()+1,'match':m[0],'context':'assistant'}),'unrelated: book-dimension fraction')
 def test_dates(self):
  self.assertEqual(numeric_disposition({'exact_line':'10/24/2026, 1:00:00 PM','column':1,'match':'10/24','context':'message_timestamp'}),'unrelated: timestamp')
 def test_quoted_ui_is_candidate_only(self):
  text=msg('Prompt','Explain the phrase "Try a different response".');ms=audit.parse(text);r={'absolute_path':'synthetic','sha256':'synthetic','conversation_id':''}
  hits=audit.candidates(r,ms,text);self.assertEqual([x['context'] for x in hits if x['kind']=='term'],['user']);self.assertTrue(all(x['classification']=='unreviewed' for x in hits))
 def test_duplicate_exports(self):
  ms=audit.parse(msg('Prompt','What is x?')+msg('Response','A.'));a={'conversation_id':'same','absolute_path':'a','sha256':'same'};b={**a,'absolute_path':'b'}
  self.assertTrue(audit.compare(a,ms,b,ms)['same_responses']);self.assertEqual(audit.compare(a,ms,b,ms)['different_answer_positions'],'')
 def test_repeated_prose(self):
  s=msg('Prompt','What is x?')+msg('Response','Repeated sentence.\n\nRepeated sentence.');self.assertEqual(len(audit.parse(s)),2)
 def test_edited_prompt_example(self):
  s=msg('Response','An edited prompt can change a question.');self.assertTrue(audit.TERMS.search(s));self.assertEqual(len(audit.parse(s)),1)
 def test_fragments_not_coalesced_or_called_branches(self):
  ms=audit.parse(msg('Prompt','What is x?')+msg('Response','First fragment.')+msg('Response','Continuation.'));self.assertEqual([m['role'] for m in ms],['user','assistant','assistant'])
 def test_apparent_alternative(self):
  s=msg('Response','Response 1 of 2\n<details><summary>Alternative branch</summary>Other answer</details>');self.assertTrue(audit.STRUCT.search(s));self.assertTrue(audit.NUM.search(s));self.assertTrue(audit.TERMS.search(s))
 def test_version_counter_not_automatically_false_positive(self):
  self.assertEqual(numeric_disposition({'exact_line':'Response 1 of 2','column':10,'match':'1 of 2','context':'assistant'}),'UNRESOLVED')
 def test_missing_metadata(self):
  p=audit.W/'synthetic-missing-metadata.fixture';p.write_text('# Synthetic\n'+msg('Prompt','What is x?')+msg('Response','A.'))
  try:
   r,_,_=audit.inspect(p);self.assertEqual(r['conversation_id'],'');self.assertEqual(r['suggested_prompts'],'')
  finally:p.unlink()
 def test_bad_utf8(self):
  p=audit.W/'synthetic-bad-utf8.fixture';p.write_bytes(b'\xff')
  try:
   with self.assertRaises(UnicodeDecodeError):audit.inspect(p)
  finally:p.unlink()
 def test_supported_depth_and_model(self):
  self.assertEqual(len(audit.parse('###### Response:\n\n'+S+' · gpt-6-thinking\n\nA.')),1)
 def test_same_id_changed_answer_is_state_difference_only(self):
  a={'conversation_id':'same','absolute_path':'a','sha256':'one'};b={**a,'absolute_path':'b','sha256':'two'}
  r=audit.compare(a,audit.parse(msg('Response','A')),b,audit.parse(msg('Response','B')));self.assertFalse(r['same_responses']);self.assertEqual(r['different_answer_positions'],'1');self.assertNotIn('branch',r)
if __name__=='__main__':
 with (audit.W/'TEST_RESULTS.txt').open('w') as f:
  result=unittest.TextTestRunner(stream=f,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(AuditTests))
 print('Synthetic tests:',result.testsRun,'failures:',len(result.failures),'errors:',len(result.errors));raise SystemExit(not result.wasSuccessful())
