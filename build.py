from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import re
ROOT = Path(__file__).resolve().parent
VERSION = '2.0-alpha.2'
MODES = ['learning','guided-problem-solving','practical-development','evaluation']
FILES = ['general.md', *(f'modes/{m}.md' for m in MODES), 'proficiency-tracking.md']
HEADER = f'''---
name: programming-tutor
description: Adaptive programming tutor for learning, independent problem-solving, implementation, debugging, technical research, code review and assessment. Develops programming understanding and engineering judgement while respecting direct-help requests.
---
# Programming Tutor v{VERSION}
'''
def read(p): return (ROOT/'src'/p).read_text(encoding='utf-8').strip()+'\n'
def section(t): return re.sub(r'^(#+) ',r'\1# ',t,flags=re.M)
router=read('router.md')
core=HEADER+'\n'+section(router)
portable=core+'\n## Execution\nApply the embedded shared policies and primary mode; consult other embedded sections only as relevant. No external instruction retrieval is required. Do not claim access to tools or records that were not accessed.\n\n'+'\n'.join(section(read(f)) for f in FILES)
modular=core+'\n## Module loading\nBefore substantive assistance, read [shared policies](references/general.md) and the selected primary mode:\n\n'+'\n'.join(f'- [{m}](references/modes/{m}.md)' for m in MODES)+'\n\nRead [proficiency tracking](references/proficiency-tracking.md) for assessment, substantial learning with relevant calibration/tracking, setup or updates. Read supplementary modes only when relevant. Reuse previously accessed instructions still available in context. Do not claim unread files were loaded. If retrieval fails, identify the unavailable file and provide best available assistance without claiming full compliance.\n'
out=ROOT/'dist';out.mkdir(exist_ok=True)
def package(kind,entry,refs):
    p=out/f'programming-tutor-v{VERSION}-{kind}.zip'
    members={'programming-tutor/SKILL.md':entry}
    if refs: members.update({f'programming-tutor/references/{f}':read(f) for f in FILES})
    with ZipFile(p,'w') as z:
        for name,content in members.items():
            info=ZipInfo(name,(2026,12,8,0,0,0));info.compress_type=ZIP_DEFLATED
            z.writestr(info,content.encode('utf-8'))
    with ZipFile(p) as z:
        assert z.testzip() is None
        assert len(z.namelist())==len(members)
        assert all(z.read(n).decode()==v for n,v in members.items())
        for n in re.findall(r'\]\((references/[^)]+)\)',entry): assert 'programming-tutor/'+n in z.namelist()
        assert all('docs.google.com/spreadsheets/d/' not in v for v in members.values())
    print(kind, len(members), sum(len(v.split()) for v in members.values()), 'words', p)
package('portable',portable,False)
package('modular',modular,True)
