#!/usr/bin/env python3
"""Check the built EPUB against the source data.

Confirms that all 6,236 verses are present in order, that every Arabic verse is
byte-identical to the Tanzil source (with the basmalah moved out of verse 1 of
surahs 2-114 except 9), and that the Latin text only differs where the three
known source typos were fixed.

Usage: python3 scripts/check_epub.py dist/Al-Quran-Arab-Latin.epub --data data
"""
import argparse, html, json, os, re, sys, zipfile
import xml.dom.minidom

p = argparse.ArgumentParser()
p.add_argument('epub')
p.add_argument('--data', default='data')
a = p.parse_args()

ep = zipfile.ZipFile(a.epub)
assert ep.namelist()[0] == 'mimetype', 'mimetype must be the first entry'
opf = ep.read('OEBPS/content.opf').decode()
files = [s + '.xhtml' for s in re.findall(r'<itemref idref="([^"]+)"', opf) if s.startswith('q')]
src = json.load(open(os.path.join(a.data, 'ara-quransimple.json'), encoding='utf-8'))['quran']
la_src = {(v['chapter'], v['verse']): v['text']
          for v in json.load(open(os.path.join(a.data, 'ara-quran-la1.json'), encoding='utf-8'))['quran']}

verses, bism, juz, sajda, surah = [], 0, 0, 0, None
for f in files:
    x = ep.read('OEBPS/' + f).decode()
    xml.dom.minidom.parseString(x)
    for m in re.finditer(r'<h1>(\d+)\. |<p class="(ar|la|bism-ar|juz)"[^>]*>(.*?)</p>', x):
        if m.group(1):
            surah = int(m.group(1))
            continue
        cls, body = m.group(2), html.unescape(m.group(3))
        if cls == 'ar':
            verses.append({'c': surah, 'ar': body})
        elif cls == 'la':
            verses[-1]['v'] = int(re.match(r'<b>(\d+)\.</b>', body).group(1))
            t = re.sub(r'^<b>\d+\.</b> ', '', body)
            if ' <i>(ayat sajdah)</i>' in t:
                sajda += 1
                t = t.replace(' <i>(ayat sajdah)</i>', '')
            verses[-1]['la'] = t
        elif cls == 'bism-ar':
            bism += 1
        else:
            juz += 1

BIS = src[0]['text'] + ' '
ar_bad, la_changed = [], []
for got, s in zip(verses, src):
    key = (s['chapter'], s['verse'])
    assert (got['c'], got['v']) == key, (got['c'], got['v'], key)
    want = s['text'][len(BIS):] if (key[1] == 1 and key[0] not in (1, 9)) else s['text']
    if got['ar'] != want:
        ar_bad.append(key)
    if got['la'] != la_src[key]:
        la_changed.append(key)

print(f'verses {len(verses)}, basmalah lines {bism}, juz markers {juz}, sajdah {sajda}')
print(f'arabic mismatches {len(ar_bad)}, latin changed {la_changed}')
ok = (len(verses) == 6236 and bism == 112 and juz == 30 and sajda == 15 and not ar_bad
      and la_changed == [(12, 34), (12, 97), (25, 34)])
print('OK' if ok else 'FAILED')
sys.exit(0 if ok else 1)
