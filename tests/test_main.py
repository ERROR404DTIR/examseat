import unittest
from main import assign
class ExamSeatTests(unittest.TestCase):
 def test_assigns_every_student_once(self):
  roster=[{"name":"A","group":"X"},{"name":"B","group":"Y"},{"name":"C","group":"X"}]
  r=assign(roster,2,2,7)
  self.assertEqual(len(r),3)
  self.assertEqual({x["name"] for x in r},{"A","B","C"})
 def test_seed_is_reproducible(self):
  roster=[{"name":str(i),"group":str(i%2)} for i in range(6)]
  self.assertEqual(assign(roster,2,3,9),assign(roster,2,3,9))
 def test_rejects_duplicate_names(self):
  with self.assertRaises(ValueError): assign([{"name":"A"},{"name":"A"}],1,2)
if __name__=="__main__": unittest.main()
