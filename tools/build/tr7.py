import json,re,ext
SK=json.load(open('/tmp/sk.json')) if not __import__('os').path.exists('sk.json') else json.load(open('sk.json'))
D={};CS={}
def bare(t):
    m=re.match(r'^([^:„]{2,16}): „(.+)“$',t);return m[2] if m else t
for l in open('en.txt'):
    l=l.rstrip('\n');p=l.split('|')
    if not p[0].isdigit():continue
    k=int(p[0]);D[SK[k]]=p[1]
    if len(p)>2:
        t=re.sub(r'^(Máma zdola|Máma|Táta|Hasiči|Hasič): ','',p[2]);CS[bare(p[1])]=t
for l in open('cs2.txt'):
    a,b=l.rstrip('\n').split('|');CS[a]=b
D.update({' skrinku':' the drawer','Chyba: ':'Error: ',' · vo vrecku ':' · in your pocket: ',' zo ':' of ','karta':'card',' a ':' and ','Moment, pripravujem chodbu…':'One moment, preparing the hallway…','Mama: „Tak ja tie dvere vykopnem!“':"Mom: „Then I'll kick the door down!“",'otcovu kartu':"Dad's card",'polieva kvety':'watering the flowers','stav ':'status ',' z 5 farieb':' of 5 colours','Balenie 3 kusy':'Pack of 3','Stavebnica Model 01':'Model 01 kit','Tak ja tie dvere vykopnem!':"Then I'll kick the door down!"})
CS["Then I'll kick the door down!"]='Tak já ty dveře vykopnu!'
for l in open('lines8.txt'):
    _,_,a,b=l.rstrip('\n').split('|');CS[a]=b
for l in open('lines9.txt'):
    _,_,a,b=l.rstrip('\n').split('|');CS[a]=b
CS['Thanks, Mom!']='Díky, mami!'
def tr(s):
    o=[];last=0
    for a,b,t,q in sorted(ext.lits(s)):
        if a<last or t not in D:continue
        e=D[t]
        if q in "'\"":e=e.replace("\\'","'").replace(q,'\\'+q)
        o.append(s[last:a]);o.append(e);last=b
    return ''.join(o)+s[last:]
PRE=[("' ťa pustil' + (/^(g)/.test(k.w) ? 'a' : '') + ' sadnúť'","' let you sit down'"),("' ti cez prestávku predstavil' + (/a$/.test(f[f.length - 1]) ? 'a' : '') + ' ďalších ľudí.'","' introduced you to more people at break.'"),("' z 3 odmietli)'","' of 3 said no)'")]
if 'MISS' in globals():
    for a,b in PRE:
        if a not in s:MISS.append(a)
        s=s.replace(a,b)
    s=tr(s)
    a="WHO2 = {"
    s=s.replace("const subt =","const CSD = "+json.dumps(CS,ensure_ascii=False)+", CSN = { Mom: 'Máma', 'Mom downstairs': 'Máma zdola', Dad: 'Táta', Firefighter: 'Hasič', 'Fire dept': 'Hasiči', Girl: 'Holka', Boy: 'Kluk', 'George, bus driver': 'Řidič Jirka', Eva: 'Eva', Lin: 'Lin', 'Principal Crane': 'Ředitel Crane', 'Ms. Harper': 'Harperová', 'Coach Brick': 'Trenér Brick', 'Janitor Walt': 'Školník Walt', 'Lunch lady': 'Kuchařka', 'Old lady': 'Stará paní', 'Garbage man': 'Popelář', 'Police officer': 'Policista', Convict: 'Vězeň', 'Locker Larry': 'Skříňkář Larry' }, sbt = t => { t = '' + t; const m = /^([^:„]{2,20}): „(.+)“$/.exec(t); if (subL === 'cs') return m ? (CSN[m[1]] || m[1]) + ': ' + (CSD[m[2]] || m[2]) : CSD[t] || t; return m ? m[1] + ': ' + m[2] : t; };\nconst subt =",1)
    s=s.replace("const e = $('say'); e.textContent = t;","const e = $('say'); e.textContent = sbt(t);")
    import os
    for f in('lab','shop','wallet','outside','crazy'):
        q=open('web_src/%s.js'%f).read();open('web/%s.js'%f,'w').write(tr(q))
