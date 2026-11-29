import unittest,sys,types,json,importlib.util,hashlib
from pathlib import Path
class E(Exception): pass
class Contract:
 def __new__(cls):
  obj=super().__new__(cls);obj.cases={};return obj
sender=types.SimpleNamespace(as_hex='owner');answer={'findings':[]}
gl=types.ModuleType('genlayer');gl.contract=types.SimpleNamespace(Contract=Contract);gl.storage=types.SimpleNamespace(TreeMap=dict)
gl.public=types.SimpleNamespace(write=lambda f:f,view=lambda f:f);gl.message=types.SimpleNamespace(sender_address=sender);gl.vm=types.SimpleNamespace(UserError=E)
gl.nondet=types.SimpleNamespace(exec_prompt=lambda *a,**k:answer)
gl.eq_principle=types.SimpleNamespace(strict_eq=lambda f:f())
gt=types.ModuleType('genlayer.types');gt.u256=int;sys.modules['genlayer']=gl;sys.modules['genlayer.types']=gt
spec=importlib.util.spec_from_file_location('contract',Path(__file__).parent/'contract.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Tests(unittest.TestCase):
 def setUp(self):
  global answer
  sender.as_hex='owner';self.c=m.RedactTrace();self.text='猫😀 email demo@example.invalid; again demo@example.invalid. API key: demo_SYNTHETIC_12345. Version 3.2.'
  self.c.commit(self.text,json.dumps(['email','access_token']));answer={'findings':[{'category':'email','quote':'demo@example.invalid'},{'category':'access_token','quote':'demo_SYNTHETIC_12345'}]}
 def result(self):
  self.c.resolve('1');return json.loads(self.c.get_case('1'))['result']
 def test_repeat_expansion(self):self.assertEqual(len(self.result()['findings']),3)
 def test_unicode_offsets(self):
  r=self.result();f=r['findings'][0];self.assertEqual(self.text[f['start']:f['end']],f['quote']);self.assertEqual(f['start'],9)
 def test_render(self):self.assertEqual(self.result()['redacted_text'],'猫😀 email [REDACTED]; again [REDACTED]. API key: [REDACTED]. Version 3.2.')
 def test_hash(self):
  r=self.result();self.assertEqual(r['redacted_sha256'],hashlib.sha256(r['redacted_text'].encode()).hexdigest())
 def test_source_hash(self):self.assertEqual(json.loads(self.c.get_case('1'))['text_sha256'],hashlib.sha256(self.text.encode()).hexdigest())
 def test_missing_quote(self):
  answer['findings'][0]['quote']='invented@example.invalid'
  with self.assertRaises(E):self.result()
 def test_unselected_category(self):
  answer['findings'][0]['category']='phone'
  with self.assertRaises(E):self.result()
 def test_duplicate_canonicalization(self):
  answer['findings'].append(answer['findings'][0].copy());self.assertEqual(len(self.result()['findings']),3)
 def test_empty(self):
  answer['findings']=[];self.assertEqual(self.result()['redacted_text'],self.text)
 def test_overlap_union(self):
  c={'text':'abcde','categories':['email','phone']};rows=self.c._validate({'findings':[{'category':'email','quote':'abcd'},{'category':'phone','quote':'cde'}]},c)
  self.assertEqual(self.c._render('abcde',rows)['merged_intervals'],[[0,5]])
 def test_adjacent_union(self):
  rows=[{'start':0,'end':3},{'start':3,'end':6}];self.assertEqual(self.c._render('abcdef',rows)['redacted_text'],'[REDACTED]')
 def test_order_independent(self):
  c=json.loads(self.c.get_case('1'));a=self.c._validate(answer,c);answer['findings'].reverse();self.assertEqual(a,self.c._validate(answer,c))
 def test_owner(self):
  sender.as_hex='other'
  with self.assertRaises(E):self.result()
 def test_immutable(self):
  self.result()
  with self.assertRaises(E):self.result()
 def test_unknown(self):
  with self.assertRaises(E):self.c.get_case('99')
 def test_bad_envelopes(self):
  for a in [[],{}, {'findings':[],'extra':1},{'findings':'oops'}]:
   with self.subTest(a=a),self.assertRaises(E):self.c._validate(a,{'text':'abc','categories':['email']})
 def test_no_extra_row_fields(self):
  answer['findings'][0]['start']=0
  with self.assertRaises(E):self.result()
 def test_input_limits(self):
  for txt,cats in [('', ['email']),('x'*4001,['email']),('abc',[]),('abc',['name']),('abc',['email','email'])]:
   with self.subTest(cats=cats),self.assertRaises(E):self.c.commit(txt,json.dumps(cats))
 def test_pagination(self):
  for off,lim in [(-1,1),(0,0),(0,51)]:
   with self.assertRaises(E):self.c.list_cases(off,lim)
 def test_repeat_overlap_occurrences(self):
  c={'text':'aaaaa','categories':['email']};r=self.c._validate({'findings':[{'category':'email','quote':'aaa'}]},c);self.assertEqual(len(r),3);self.assertEqual(self.c._render('aaaaa',r)['redacted_text'],'[REDACTED]')
if __name__=='__main__':unittest.main()

