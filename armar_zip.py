import zipfile, os, re
s = open('skills/condor/SKILL.md', encoding='utf8').read()
m = re.search(r'^description:\s*(.*)$', s, re.M); print('desc chars', len(m.group(1)))
z = zipfile.ZipFile('dist/condor.zip', 'w', zipfile.ZIP_DEFLATED)
for r, d, fs in os.walk('skills/condor'):
    for f in fs:
        p = os.path.join(r, f); z.write(p, os.path.relpath(p, 'skills').replace(os.sep, '/'))
z.close(); print(len(zipfile.ZipFile('dist/condor.zip').namelist()), os.path.getsize('dist/condor.zip'))
