import zipfile, os, re
s = open('skills/condor/SKILL.md', encoding='utf8').read()
m = re.search(r'^description:\s*(.*)$', s, re.M); print('desc chars', len(m.group(1)))
assert len(m.group(1)) <= 1024, 'la descripción supera 1024 caracteres (claude.ai la rechaza)'
z = zipfile.ZipFile('dist/condor.zip', 'w', zipfile.ZIP_DEFLATED)
for r, d, fs in os.walk('skills/condor'):
    d[:] = [x for x in d if x != '__pycache__']
    for f in fs:
        if f.endswith('.pyc'): continue
        p = os.path.join(r, f); arc = os.path.relpath(p, 'skills').replace(os.sep, '/')
        if f.endswith(('.md', '.py', '.html', '.json', '.txt')):
            z.writestr(arc, open(p, 'rb').read().replace(b'\r\n', b'\n'))
        else:
            z.write(p, arc)
z.close(); print(len(zipfile.ZipFile('dist/condor.zip').namelist()), os.path.getsize('dist/condor.zip'))
