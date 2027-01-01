import json, subprocess
subprocess.run(['python3','build_vocab.py'],cwd='src',check=True,capture_output=True)
subprocess.run(['python3','src/lessons_src.py'],check=True,capture_output=True)
les=json.load(open('lessons.json'))
d=json.load(open('exercises.json')); v=json.load(open('vocab.json'))
def safe(s): return s.replace('</','<\\/')
s=open('template.html').read()
s=s.replace('/*__DATA__*/',safe(json.dumps({'exercises':d,'vocab':v,'lessons':les},ensure_ascii=False)))
s=s.replace('/*__STRESS__*/',safe(open('src/stress.json').read()))
s=s.replace('/*__SPEECH__*/',safe(open('src/speech.js').read()))
s=s.replace('/*__ENGINE__*/',safe(open('src/engine.js').read()))
numdata=open('src/numbers_data.json').read()
numjs=open('src/numbers.js').read()
assert '/*__NUMDATA__*/null' in numjs
s=s.replace('/*__NUMBERS__*/',safe(numjs.replace('/*__NUMDATA__*/null',numdata)))
s=s.replace('/*__APP__*/',safe(open('src/app.js').read()))
s=s.replace('/*__SRS__*/',safe(open('src/srs.js').read()))
s=s.replace('/*__FBCONFIG__*/',safe(open('src/firebase-config.js').read()))
s=s.replace('/*__CLOUD__*/',safe(open('src/cloud.js').read()))
open('index.html','w').write(s)
print('ok',len(d),'exercises',len(v),'words',sum(len(x['exercises']) for x in les['lessons'].values()),'lesson items',len(s)//1024,'KB')

# ---------- Language Islands page ----------
import re, sys
sys.path.insert(0,'src')
import islands_data
tpl=open('template.html').read()
css=re.search(r'<style>\s*(.*?)</style>',tpl,re.S).group(1)
h=open('islands_template.html').read()
h=h.replace('/*__CSS__*/',css)
h=h.replace('/*__ISLANDS__*/',safe(json.dumps(islands_data.as_json(),ensure_ascii=False)))
h=h.replace('/*__STRESS__*/',safe(open('src/stress.json').read()))
h=h.replace('/*__SPEECH__*/',safe(open('src/speech.js').read()))
h=h.replace('/*__IAPP__*/',safe(open('src/islands.js').read()))
h=h.replace('/*__FBCONFIG__*/',safe(open('src/firebase-config.js').read()))
h=h.replace('/*__ISLANDS_CLOUD__*/',safe(open('src/islands-cloud.js').read()))
assert '/*__' not in h
open('islands.html','w').write(h)
print('islands',len(islands_data.ISLANDS),'islands',len(islands_data.flat()),'phrases',len(h)//1024,'KB')
