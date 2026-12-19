import os,sys,subprocess
base,new,out=sys.argv[1:4]
res=[]
for root,_,fs in os.walk(new):
    for f in fs:
        n=os.path.join(root,f); rel=os.path.relpath(n,new); b=os.path.join(base,rel)
        if os.path.exists(b):
            if open(b,'rb').read()==open(n,'rb').read(): continue
            d=subprocess.run(['diff','-u','--label','a/'+rel,'--label','b/'+rel,b,n],capture_output=True).stdout
            res.append(("diff --git a/%s b/%s\n"%(rel,rel)).encode()+d)
        else:
            d=subprocess.run(['diff','-uN','--label','/dev/null','--label','b/'+rel,'/dev/null',n],capture_output=True).stdout
            res.append(("diff --git a/%s b/%s\nnew file mode 100644\n"%(rel,rel)).encode()+d)
open(out,'wb').write(b''.join(res))
