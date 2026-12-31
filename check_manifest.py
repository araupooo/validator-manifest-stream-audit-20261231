import hashlib
def accept(old,new):
 return new['master']==old['master'] and new['sequence']>old['sequence'] and bool(new.get('signing'))
old={'master':'M1','sequence':5,'signing':'E1','domain':'example.com'}
cases=[("rotation_accepted",accept(old,{'master':'M1','sequence':6,'signing':'E2'})),("replay_rejected",not accept(old,{'master':'M1','sequence':5,'signing':'E2'})),("stale_rejected",not accept(old,{'master':'M1','sequence':4,'signing':'E2'})),("master_mismatch_rejected",not accept(old,{'master':'M2','sequence':6,'signing':'E2'})),("domain_present",bool(old.get('domain')))]
for name,ok in cases:
 assert ok,name
 print(name,"ok",ok,"sha256",hashlib.sha256(name.encode()).hexdigest())
print("ALL_CHECKS_PASSED")
