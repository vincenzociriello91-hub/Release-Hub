import bz2, pathlib, hashlib, sys
p=pathlib.Path(sys.argv[1]); d=p.read_bytes()
old=pathlib.Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(old).hexdigest()=="6b59c97704577ed75ab3de8e7b5caa5d9c24d821853521a97cf69e6789ed5167"
assert d[:8]==b"BSDIFF40"
def offset(s):
  n=int.from_bytes(s,'little'); return -(n&((1<<63)-1)) if n>>63 else n
cl,dl,n=map(offset,[d[8:16],d[16:24],d[24:32]])
assert 0<=cl<=len(d) and 0<=dl<=len(d) and n==10926797
ctrl=bz2.decompress(d[32:32+cl]); diff=bz2.decompress(d[32+cl:32+cl+dl]); extra=bz2.decompress(d[32+cl+dl:])
out=bytearray();op=di=ei=0
for i in range(0,len(ctrl),24):
 if len(out)==n:break
 x,y,z=map(offset,[ctrl[i:i+8],ctrl[i+8:i+16],ctrl[i+16:i+24]])
 assert x>=0 and y>=0 and len(out)+x+y<=n and di+x<=len(diff) and ei+y<=len(extra)
 out.extend(((diff[di+j]+(old[op+j] if 0<=op+j<len(old) else 0))&255 for j in range(x)))
 di+=x;op+=x;out.extend(extra[ei:ei+y]);ei+=y;op+=z
assert len(out)==n and hashlib.sha256(out).hexdigest()=="442591d5c5d8111fdaad775ff84cf53546e62a412081eba999332206a25b1d55"
pathlib.Path(sys.argv[3]).write_bytes(out)
