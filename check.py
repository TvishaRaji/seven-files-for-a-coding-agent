"""In-memory only. Run python3 check.py to replay the fixture."""
class Demo:
 def __init__(self):
  self.moved=set()
  self.locked=True
 def move(self,selection):
  jobs=set(selection)-self.moved
  if {'A','B'} <= (jobs|self.moved):return 'conflict'
  if self.locked:jobs.discard('C')
  self.moved.update(jobs)
  return len(jobs)
if __name__=='__main__':
 d=Demo()
 assert d.move('AB')=='conflict' and not d.moved
 print('01  Duplicate names blocked')
 assert d.move('AC')==1 and d.moved=={'A'}
 print('02  A moved, C locked')
 assert d.move('C')==0
 print('03  Locked retry moved nothing')
 d.locked=False
 assert d.move('C')==1 and d.moved=={'A','C'}
 print('04  C moved after unlock')
 assert d.move('AC')==0 and d.moved=={'A','C'}
 print('05  Repeat moved nothing')
