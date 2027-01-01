import unittest
from scripts.feedback_markup import render_feedback
from scripts.build_site import render

class FeedbackTests(unittest.TestCase):
 def test_statistics_validate_and_do_not_invent_activity(self):
  self.assertNotIn('1544',render_feedback('service','x',render))
  for stats in [{'count':-1,'average':3},{'count':2,'average':float('nan')},{'count':True,'average':2},{'count':4,'average':6}]:
   with self.assertRaises(ValueError):render_feedback('service','x',render,stats)
  self.assertIn('3.9',render_feedback('service','x',render,{'count':1544,'average':3.9}))
 def test_subject_and_identifier_are_escaped(self):
  markup=render_feedback('page','"><script>alert(1)</script>',render,prefix='x" onmouseover="bad')
  self.assertNotIn('<script>',markup)
  self.assertIn('&quot;',markup)
 def test_page_and_service_have_distinct_controls(self):
  page=render_feedback('page','about.html',render)
  service=render_feedback('service','new-request',render)
  self.assertIn('data-feedback="yes"',page)
  self.assertNotIn('name="score"',page)
  self.assertEqual(service.count('name="score"'),5)
  self.assertNotIn('name="reason"',service)
 def test_states_languages_and_reasons_follow_the_drawn_frames(self):
  page=render_feedback('page','x',render,state='open-no',connected=True)
  self.assertIn('data-state="open" data-choice="no"',page)
  self.assertEqual(page.count('data-reason-group="no"'),4)
  self.assertNotIn('data-reason-group="no" hidden',page)
  self.assertEqual(page.count('data-reason-group="yes" hidden'),4)
  self.assertNotIn('معاينة محلية',page)
  self.assertIn('معاينة محلية',render_feedback('page','x',render))
  service=render_feedback('service','x',render,state='submitted',lang='en',score=4)
  self.assertIn('lang="en" dir="ltr"',service)
  self.assertIn('(4.0)',service)
  for options in ({'state':'open-maybe'},{'lang':'fr'},{'score':6}):
   with self.assertRaises(ValueError):render_feedback('service','x',render,**options)
