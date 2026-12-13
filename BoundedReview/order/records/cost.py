from difflib import SequenceMatcher
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent.parent)
for label in ['aster','birch']:
    draft=Path("records",label+"_draft.md").read_text().split()
    final=Path(label+".md").read_text().split()
    review=sum(j2-j1 for tag,i1,i2,j1,j2 in SequenceMatcher(None,draft,final,autojunk=False).get_opcodes() if tag in ("insert","replace"))
    print(label, 'draft',len(draft),'review',review,'final',len(final),'eligible on size',len(draft)<=1650 and review<=550 and len(final)<=1800)
