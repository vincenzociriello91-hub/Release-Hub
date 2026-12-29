import bz2, pathlib, hashlib, sys
p=pathlib.Path(sys.argv[1]); d=p.read_bytes()
old=pathlib.Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(old).hexdigest()=="eff9a992f25f0aafd2a203f1959c52c3c41db4f31896a566f35ed38c58b7b55b"
assert d[:8]==b"BSDIFF40"
def offset(s):
  n=int.from_bytes(s,'little'); return -(n&((1<<63)-1)) if n>>63 else n
cl,dl,n=map(offset,[d[8:16],d[16:24],d[24:32]])
assert 0<=cl<=len(d) and 0<=dl<=len(d) and n==10922701
ctrl=bz2.decompress(d[32:32+cl]); diff=bz2.decompress(d[32+cl:32+cl+dl]); extra=bz2.decompress(d[32+cl+dl:])
out=bytearray();op=di=ei=0
for i in range(0,len(ctrl),24):
 if len(out)==n:break
 x,y,z=map(offset,[ctrl[i:i+8],ctrl[i+8:i+16],ctrl[i+16:i+24]])
 assert x>=0 and y>=0 and len(out)+x+y<=n and di+x<=len(diff) and ei+y<=len(extra)
 out.extend(((diff[di+j]+(old[op+j] if 0<=op+j<len(old) else 0))&255 for j in range(x)))
 di+=x;op+=x;out.extend(extra[ei:ei+y]);ei+=y;op+=z
assert len(out)==n and hashlib.sha256(out).hexdigest()=="70bd7db1b9ecc9d84916739473b3c733563f22a18a94b8c3b8a1e622e6283efa"
pathlib.Path(sys.argv[3]).write_bytes(out)
