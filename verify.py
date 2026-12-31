"""Fresh compilation, Lean axiom inventory and replay of both proof modules
with the Lean distribution's leanchecker. See README.md. No network calls in this script.
"""
from pathlib import Path
import hashlib, os, re, shutil, subprocess, sys, tempfile, time
root = Path(__file__).resolve().parent
out = root / 'local-run'
out.mkdir(exist_ok=True)
(out/'report.txt').write_text('Replay started. Check exit code.\n', encoding='utf8')
env = os.environ.copy()
env.setdefault('LEAN_NUM_THREADS','2')
def sha(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()
def run(work,command,args,name):
    exe = shutil.which(command, path=env['PATH'])
    if not exe:
        raise SystemExit('Missing '+command)
    t = time.monotonic()
    print('Running',command,*args,flush=True)
    result = subprocess.run([exe,*args],cwd=work,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    log = result.stdout.decode('utf-8',errors='replace').replace('\r\n','\n')
    (out/name).write_text(log,encoding='utf8')
    report.append(command+' '+' '.join(args)+f'    exit {result.returncode}    {time.monotonic()-t:.1f} s')
    if result.returncode or 'error:' in log or 'warning:' in log:
        print(command, 'exit code', result.returncode, log[:2400])
        raise SystemExit('Check '+str(out/name))
    return log
report = []
for f in ['Light.lean','Solution.lean','Audit.lean','lean-toolchain','lakefile.toml','lake-manifest.json','Index.tsv']:
    report.append(f+'    '+sha(root/f))
if (root/'SHA256.txt').exists():
    for l in (root/'SHA256.txt').read_text(encoding='utf8').splitlines():
        digest,n=l.split('  ',1)
        if sha(root/n)!=digest:
            raise SystemExit('Changed file: '+n)
src = (root/'Light.lean').read_text(encoding='utf8')
sol = (root/'Solution.lean').read_text(encoding='utf8')
if re.findall(r'^import (\S+)', sol, re.M) != ['Light']:
    raise SystemExit('Unexpected solution import')
src += '\n'+sol.replace('import Light\n','',1)
names = re.findall(r'^#print axioms (\S+)',(root/'Audit.lean').read_text(encoding='utf8'),re.M)
if len(names)!=390 or len(set(names))!=len(names) or len(names)!=len(re.findall(r'^(?:@\[[^\]]+\]\s+)?(?:theorem|lemma) ',src,re.M)):
    raise SystemExit('Public theorem count mismatch')
if re.search(r'^(?:unsafe|axiom |opaque |#\w|macro |elab |run_cmd)|\b(?:sorry|native_decide|sorryAx)\b',src,re.M):
    raise SystemExit('Unexpected proof escape or command')
if not all(m.startswith('Mathlib.') for m in re.findall(r'^import (\S+)',src,re.M)):
    raise SystemExit('Unexpected import')
allowed = {'propext','Classical.choice','Quot.sound'}
with tempfile.TemporaryDirectory(dir=root,prefix='rebuild-') as wd:
    work = Path(wd)
    for n in ['Light.lean','Solution.lean','Audit.lean','lean-toolchain']:
        shutil.copyfile(root/n,work/n)
    paths = [str(Path(x).resolve()) for x in env.get('LEAN_PATH','').split(os.pathsep) if x]
    env['LEAN_PATH'] = os.pathsep.join([str(work),*paths])
    version = run(work,'lean',['--version'],'version.txt').strip()
    if 'version 4.37.0,' not in version: raise SystemExit('Unexpected Lean toolchain: '+version)
    report.append(version)
    run(work,'lean',['-DautoImplicit=false','-o','Light.olean','Light.lean'],'build.log')
    run(work,'lean',['-DautoImplicit=false','-o','Solution.olean','Solution.lean'],'solution.log')
    log = run(work,'lean',['Audit.lean'],'axioms.log')
    found = {}
    for n,ax in re.findall(r"^'(\S+)' depends on axioms:\s*\[([^\]]*)\]",log,re.M):
        found[n]={a.strip() for a in ax.split(',') if a.strip()}
    for n in re.findall(r"^'(\S+)' does not depend on any axioms",log,re.M):
        found[n]=set()
    if set(found)!=set(names):raise SystemExit('Missing or unexpected names '+str(set(found)^set(names)))
    used = set().union(*found.values())
    if used-allowed: raise SystemExit('Extra axioms '+str(used-allowed))
    report.append('Public theorem declarations audited: '+str(len(found)))
    report.append('Dependencies: '+', '.join(sorted(used)))
    replay=run(work,'leanchecker',['-v','Light'],'kernel.log')
    if 'replaying Light' not in replay: raise SystemExit('Missing replay confirmation')
    replay=run(work,'leanchecker',['-v','Solution'],'solution-kernel.log')
    if 'replaying Solution' not in replay: raise SystemExit('Missing solution replay confirmation')
report.append('PASS')
(out/'report.txt').write_text('\n'.join(report)+'\n',encoding='utf8')
print('\n'.join(report[-9:]))
