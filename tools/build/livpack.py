# spojí textúry obývačky (lv_*, lx_*) do jedného súboru game/a/livt.json (webová verzia smie mať najviac 512 súborov)
import base64,glob,json,os,sys
S,O=sys.argv[1],sys.argv[2];T={'jpg':'image/jpeg','webp':'image/webp'}
D={os.path.basename(f):f"data:{T[f.rsplit('.',1)[1]]};base64,"+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(S+'/lv_*')+glob.glob(S+'/lx_*'))}
json.dump(D,open(O,'w'),separators=(',',':'));print(len(D),os.path.getsize(O)/1e6)
