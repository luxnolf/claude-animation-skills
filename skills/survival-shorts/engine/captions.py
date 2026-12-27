#!/usr/bin/env python3
"""Turns word timings into the CAPTIONS list for src/shots.js: 1 to 3 words per caption, broken at punctuation.

    python3 captions.py <voiceover.words.json>    # from kit/words.py; paste the output over CAPTIONS in src/shots.js
"""
import json
import re
import sys


TAIL = 1.9   # seconds held after the last word, for the closing question
SMALL = {'a', 'an', 'the', 'at', 'to', 'of', 'in', 'on', 'and', 'or', 'but', 'for', 'with', 'by', 'it', 'is', 'like', 'as', 'so'}


def chunks(words, maxw=3, maxc=18):
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        text = ' '.join(x['w'] for x in cur)
        stop = re.search(r'[.,?!;:]$', w['w'])
        dangling = w['w'].lower() in SMALL and i + 1 < len(words) and len(cur) < maxw + 1
        if stop or ((len(cur) >= maxw or len(text) >= maxc) and not dangling):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def lines(ws,mx=36):   # each sentence cut into even lines, at commas where possible, never a lone word
    out=[]; S=[]
    for w in ws:
        S.append(w)
        if not re.search(r'[.?!]$',w['w']): continue
        n=len(S); best=[(0,None)]+[(1e9,None)]*n
        for j in range(1,n+1):
            for i in range(j):
                q=len(' '.join(x['w'] for x in S[i:j]))
                if q>mx and j-i>1: continue
                c=best[i][0]+(.72*mx-min(q,.72*mx))**2/20+(0 if j==n or S[j-1]['w'].endswith(',') else 9)+(25 if j-i==1 and n>1 else 0)+3
                if c<best[j][0]: best[j]=(c,i)
        k=n; r=[]
        while k: i=best[k][1]; r.append(S[i:k]); k=i
        out+=r[::-1]; S=[]
    return out+([S] if S else [])

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    words = json.load(open(sys.argv[1]))
    print('export const CAPTIONS = [')
    groups = chunks(words)
    for i, g in enumerate(groups):
        text = re.sub(r'[.,;:]+$', '', ' '.join(x['w'] for x in g)).replace("'", "\\'")
        end = f", {g[-1]['e'] + .45:.2f}" if i == len(groups) - 1 else ''
        print(f"  [{g[0]['s']:.2f}, '{text}'{end}],")
    print('];')
    print(f'export const DURATION = {words[-1]["e"] + TAIL:.2f};')


if __name__ == '__main__':
    main()
