import re,sys
BS=chr(92)
s=open(sys.argv[1],encoding='utf-8').read()
res=[];i=0
while i<len(s):
    c=s[i]
    if s.startswith('--[[',i):
        j=s.find(']]',i); i=j+2; continue
    if s.startswith('--',i):
        j=s.find(chr(10),i); j=len(s) if j<0 else j; i=j; continue
    if c in '"'+"'":
        q=c; i+=1
        start=i
        while i<len(s) and s[i]!=q:
            if s[i]==BS: i+=1
            elif s[i]==chr(10): print('UNFINISHED STRING (line break inside quotes) at line', s.count(chr(10),0,start)+1); break
            i+=1
        i+=1; res.append(' '); continue
    res.append(c); i+=1
code=''.join(res)
stack=[]
for ln,l in enumerate(code.split(chr(10)),1):
    for m in re.finditer(r'\b(function|if|elseif|end|for|while|do|repeat|until)\b',l):
        w=m.group(1)
        if w in ('function','if','repeat'): stack.append([w,ln])
        elif w in ('for','while'): stack.append([w,ln,False])
        elif w=='do':
            if stack and stack[-1][0] in ('for','while') and not stack[-1][2]: stack[-1][2]=True
            else: stack.append(['do',ln])
        elif w=='until':
            if stack and stack[-1][0]=='repeat': stack.pop()
        elif w=='end':
            if not stack: print('extra end at line',ln)
            else: stack.pop()
print('unclosed blocks:', stack if stack else 'none')
print('parens', code.count('(')-code.count(')'), 'braces', code.count('{')-code.count('}'), 'brackets', code.count('[')-code.count(']'))

# Lua / LuaJIT: at most 200 locals active in one function (the main chunk counts every file-level local)
import re as _re
_n = 0
for _l in open(sys.argv[1], encoding='utf-8').read().split('\n'):
    _m = _re.match(r'^local (function )?([A-Za-z_][\w, ]*)', _l)
    if _m:
        _n += 1 if _m.group(1) else len(_m.group(2).split('=')[0].split(','))
print('file-level locals', _n, '(limit 200)' + ('  TOO MANY' if _n > 190 else ''))
