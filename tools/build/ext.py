import re,json
SKc='áäčďéíĺľňóôŕšťúýžÁÄČĎÉÍĽŇÓÔŠŤÚÝŽ'
def lits(s):
    # JS reťazce '...' a časti `...`
    out=[];i=0;n=len(s)
    while i<n:
        c=s[i]
        if c=='/' and s[i+1:i+2]=='/' and (i==0 or s[i-1] in ' \n;}{'):
            i=s.find('\n',i);i=n if i<0 else i;continue
        if c in "'\"":
            j=i+1
            while j<n and s[j]!=c:
                if s[j]=='\\':j+=1
                if s[j]=='\n':break
                j+=1
            out.append((i+1,j,s[i+1:j],c));i=j+1;continue
        if c=='`':
            j=i+1;st=j;d=0
            while j<n:
                if s[j]=='\\':j+=2;continue
                if s[j]=='`' :break
                if s[j:j+2]=='${':
                    out.append((st,j,s[st:j],'`'));k=j+2;d=1
                    while d:
                        if s[k] in "'\"":
                            q=s[k];k0=k+1;k+=1
                            while s[k]!=q:k+=2 if s[k]=='\\' else 1
                            out.append((k0,k,s[k0:k],q))
                        elif s[k]=='`':
                            k0=k+1;k+=1
                            while s[k]!='`':k+=1
                            out.append((k0,k,s[k0:k],'`'))
                        elif s[k]=='{':d+=1
                        elif s[k]=='}':d-=1
                        k+=1
                    j=k;st=j;continue
                j+=1
            out.append((st,j,s[st:j],'`'));i=j+1;continue
        if c=='/' and re.search(r'[=(,:!&|?;{}\[]\s*$',s[max(0,i-3):i]): # regex
            j=i+1;cl=False
            while j<n and s[j]!='\n':
                if s[j]=='\\':j+=2;continue
                if s[j]=='[':cl=True
                elif s[j]==']':cl=False
                elif s[j]=='/' and not cl:break
                j+=1
            i=j+1;continue
        i+=1
    return out
W=set('je sa si na nie do ti ma mi to tu sem von ako ale kde este uz len pre pri od za po zo so ho mu jej mam mas dam daj pod nad'.split())
def sk(t):
    if any(c in SKc for c in t):return True
    w=re.findall(r'[A-Za-z]+',t);return len(w)>1 and any(x.lower() in W for x in w)
if __name__=='__main__':
    S={}
    for f in('game','lab','shop','wallet','outside','crazy'):
        s=open('web/%s.js'%f).read()
        for a,b,t,q in lits(s):
            if len(t)<900 and re.search('[A-Za-zÁ-ž]{2}',t) and (sk(t) or re.match(r"^[A-ZÁ-Ž][a-zá-ž]+( [a-zá-ž]+)*[.!?…]?$",t)):S.setdefault(t,f)
    json.dump(list(S),open('/tmp/sk.json','w'),ensure_ascii=False)
    for i,t in enumerate(S):print(i,t)
