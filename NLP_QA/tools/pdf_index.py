"""선정한 TeX 기반 PDF만을 위한 읽기 전용 페이지 색인. OCR/범용 PDF 파서가 아님."""
import re,zlib
from pathlib import Path

def pages(path):
    data=Path(path).read_bytes(); objs={int(m[1]):m[2] for m in re.finditer(rb'(?m)^\s*(\d+) 0 obj\b(.*?)endobj',data,re.S)}
    def stream(b):
        s=re.search(rb'\bstream\r?\n(.*?)\r?\n?endstream',b,re.S)
        if not s:return b''
        d=s[1];return zlib.decompress(d) if b'FlateDecode' in b[:s.start()] else d
    for b in list(objs.values()):
        if not re.search(rb'/Type\s*/ObjStm',b[:200]):continue
        s=stream(b);first=int(re.search(rb'/First\s+(\d+)',b)[1]); nums=list(map(int,s[:first].split())); pairs=list(zip(nums[::2],nums[1::2]));
        for i,(n,ofs) in enumerate(pairs):objs[n]=s[first+ofs:first+pairs[i+1][1] if i+1<len(pairs) else len(s)]
    def refs(s):return [int(x) for x in re.findall(rb'(\d+)\s+0\s+R',s)]
    pages_root=next(refs(re.search(rb'/Pages\s+(\d+\s+0\s+R)',b)[1])[0] for b in objs.values() if re.search(rb'/Type\s*/Catalog\b',b[:500]))
    def walk(n):
        b=objs[n];kids=re.search(rb'/Kids\s*\[(.*?)\]',b,re.S)
        if kids:
            for c in refs(kids[1]):yield from walk(c)
        else:yield n
    for n in walk(pages_root):
        con=re.search(rb'/Contents\s*(\[.*?\]|\d+\s+0\s+R)',objs[n],re.S);txt=[]
        for k in refs(con[1]) if con else []:
            for cmd in re.findall(rb'\bBT\b(.*?)\bET\b',stream(objs[k]),re.S):
                for t in re.finditer(rb'\(((?:\\.|[^()\\])*)\)|<([0-9A-Fa-f]+)>',cmd,re.S):
                    if t[2]:
                        try:s=bytes.fromhex(t[2].decode())
                        except ValueError:continue
                    else:s=re.sub(rb'\\([0-7]{1,3}|.)',lambda m:bytes([int(m[1],8)%256]) if m[1].isdigit() and all(c in b'01234567' for c in m[1]) else m[1],t[1])
                    txt.append(s.decode('latin1'))
                txt.append(' ')
        yield ''.join(txt)

if __name__=='__main__':
    import sys
    for i,t in enumerate(pages(sys.argv[1]),1):print(i, re.sub(r'\s+',' ',t)[:160])
