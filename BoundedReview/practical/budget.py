from pathlib import Path
from difflib import SequenceMatcher
import os
os.chdir(Path(__file__).resolve().parent)
for name in ["iris","cedar"]:
    for ext in ["md","hpp"]:
        def tokens(base):
            contents=Path(base+"."+ext).read_text()
            return contents.split() if ext=="md" else [x for x in contents.splitlines() if x.strip()]
        a,b=tokens("records/"+name+"_draft"),tokens(name)
        add=sum(y-x for op,_,__,x,y in SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op in ("insert","replace"))
        print(name,ext,len(a),add,len(b))
        maxlen,lim=(900,450) if ext=="md" else (100,40)
        assert max(len(a),len(b))<=maxlen and add<=lim
