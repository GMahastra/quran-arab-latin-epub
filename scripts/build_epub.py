#!/usr/bin/env python3
"""Build the Arabic + Latin Quran EPUB.

Usage (from the repo root, after scripts/fetch_data.sh):
    python3 scripts/make_cover.py build/cover.jpg
    python3 scripts/build_epub.py --data data --cover build/cover.jpg --out dist/Al-Quran-Arab-Latin.epub

Inputs (in --data, downloaded by scripts/fetch_data.sh):
    ara-quransimple.json  Tanzil Quran Text (Simple), via fawazahmed0/quran-api
    ara-quran-la1.json    As-recited Latin transliteration (quran411.com), via fawazahmed0/quran-api
    info.json             Juz and sajdah metadata, via fawazahmed0/quran-api
    surah-kemenag.json    Surah names in Indonesian convention, from the quran-kemenag npm package
"""
import argparse, datetime, html, json, os, uuid, zipfile

p = argparse.ArgumentParser()
p.add_argument('--data', default='data')
p.add_argument('--cover', default='build/cover.jpg')
p.add_argument('--out', default='dist/Al-Quran-Arab-Latin.epub')
args = p.parse_args()


def load_q(name):
    q = json.load(open(os.path.join(args.data, name), encoding='utf-8'))['quran']
    return {(v['chapter'], v['verse']): v['text'] for v in q}


AR = load_q('ara-quransimple.json')
LA = load_q('ara-quran-la1.json')
INFO = json.load(open(os.path.join(args.data, 'info.json'), encoding='utf-8'))
KS = {s['surah_id']: s for s in json.load(open(os.path.join(args.data, 'surah-kemenag.json'), encoding='utf-8'))}
assert len(AR) == 6236 and len(LA) == 6236 and len(KS) == 114

# Basmalah: the Arabic dataset prefixes it to verse 1 of surahs 2-114 (except 9).
# Tanzil's own layout and the Indonesian mushaf keep it outside the verse, and the
# Latin data has no basmalah there, so it is shown as its own line above the surah.
BISM_AR, BISM_LA = AR[(1, 1)], LA[(1, 1)]
stripped = 0
for c in range(2, 115):
    if AR[(c, 1)].startswith(BISM_AR + ' '):
        AR[(c, 1)] = AR[(c, 1)][len(BISM_AR) + 1:]
        stripped += 1
assert stripped == 112, stripped

# Three obvious data-entry glitches in the Latin source.
for k, (bad, good) in {(12, 34): ("Huswas_Samee'ul", "Huwas Samee'ul"),
                       (12, 97): ("zunoo =banaaa", "zunoobanaaa")}.items():
    assert bad in LA[k], k
    LA[k] = LA[k].replace(bad, good)
t = LA[(25, 34)]
assert t.startswith('(') and t.endswith(')section'), t
LA[(25, 34)] = t[1:-len(')section')].strip()
for k, t in LA.items():
    assert '=' not in t and '_' not in t and 'section' not in t, k

CH = {c['chapter']: c for c in INFO['chapters']}
JUZ_START = {(j['start']['chapter'], j['start']['verse']): j['juz'] for j in INFO['juzs']['references']}
SAJDA = {(s['chapter'], s['verse']) for s in INFO['sajdas']['references']}
assert len(JUZ_START) == 30 and len(SAJDA) == 15


def rev(c):
    return 'Makkiyah' if CH[c]['revelation'].lower().startswith('mec') else 'Madaniyah'


def e(s):
    return html.escape(s, quote=False)


CSS = """body { margin: 0 0.4em; }
h1 { text-align: center; font-size: 1.3em; margin: 0.4em 0 0.1em; }
p.ar-title { text-align: center; font-size: 1.4em; margin: 0 0 0.1em; }
p.meta { text-align: center; font-size: 0.85em; margin: 0 0 0.8em; }
p.juz { text-align: center; font-weight: bold; margin: 1em 0 0.6em; }
p.bism-ar { text-align: center; font-size: 1.35em; margin: 0.6em 0 0.1em; }
p.bism-la { text-align: center; font-style: italic; margin: 0 0 1em; }
p.ar { text-align: right; font-size: 1.35em; line-height: 1.9; margin: 0.7em 0 0.15em; }
p.la { text-align: left; margin: 0 0 0.6em; }
p.cont { text-align: center; font-size: 0.85em; margin: 0.4em 0 0.8em; }
h2 { font-size: 1.15em; margin: 1em 0 0.4em; }
p.note { margin: 0 0 0.6em; }
"""


def page(title, body):
    return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
            '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="id" xml:lang="id">\n'
            f'<head><meta charset="utf-8"/><title>{e(title)}</title>'
            '<link rel="stylesheet" type="text/css" href="style.css"/></head>\n'
            f'<body>\n{body}\n</body>\n</html>\n')


def ar_p(cls, text):
    return f'<p class="{cls}" dir="rtl" lang="ar" xml:lang="ar">{e(text)}</p>'


def verse_html(c, v):
    extra = ' <i>(ayat sajdah)</i>' if (c, v) in SAJDA else ''
    return ar_p('ar', AR[(c, v)]) + f'\n<p class="la"><b>{v}.</b> {e(LA[(c, v)])}{extra}</p>'


# Small XHTML files: a new file at every surah start and every juz start, plus a
# size cap so the ESP32-based Xteink never has to lay out a huge chapter.
MAX_BYTES = 40_000
files, toc, cur = [], [], None
for c in range(1, 115):
    name_id, nverses = KS[c]['surah_name'], len(CH[c]['verses'])
    for v in range(1, nverses + 1):
        juz = JUZ_START.get((c, v))
        if v == 1 or juz or cur is None or cur['size'] > MAX_BYTES:
            cur = {'name': f'q{len(files) + 1:03d}.xhtml', 'title': f'{c}. {name_id}', 'parts': [], 'size': 0}
            files.append(cur)
            if juz:
                toc.append((f'Juz {juz}  ({c}:{v})', cur['name']))
            if v == 1:
                toc.append((f'{c}. {name_id}', cur['name']))
            else:
                cur['parts'].append(f'<p class="cont">{e(name_id)}, lanjutan ayat {v}</p>')
        if juz:
            cur['parts'].append(f'<p class="juz">Juz {juz}</p>')
        if v == 1:
            head = (f'<h1>{c}. {e(name_id)}</h1>\n' + ar_p('ar-title', KS[c]['surah_name_arabic'].strip()) +
                    f'\n<p class="meta">{e(KS[c]["surah_name_bahasa"])} | {nverses} ayat | {rev(c)}</p>')
            if c not in (1, 9):
                head += '\n' + ar_p('bism-ar', BISM_AR) + f'\n<p class="bism-la">{e(BISM_LA)}</p>'
            cur['parts'].append(head)
        vh = verse_html(c, v)
        cur['parts'].append(vh)
        cur['size'] += len(vh.encode('utf-8'))

ABOUT = """<h1>Tentang edisi ini</h1>
<p class="note">Berisi teks Arab dan transliterasi Latin untuk 6.236 ayat dalam 114 surah, dengan penanda awal juz dan ayat sajdah. Daftar isi memuat setiap surah dan awal setiap juz.</p>
<h2>Teks Arab</h2>
<p class="note">Tanzil Quran Text (Simple), dari Tanzil Project (tanzil.net), lisensi Creative Commons Attribution 3.0. Teks Arab disalin apa adanya. Basmalah di awal surah ditampilkan sebagai baris tersendiri di atas ayat 1, sesuai tata letak Tanzil. Untuk pembaruan teks, lihat tanzil.net.</p>
<p class="note">Teks ini memakai ejaan imla'i (ejaan Arab standar), bukan Rasm Utsmani seperti Mushaf Standar Indonesia. Kata dan bacaannya sama, tetapi tulisan beberapa kata terlihat berbeda.</p>
<h2>Transliterasi Latin</h2>
<p class="note">Gaya "sesuai bacaan" (kata disambung seperti saat dibaca), dari quran411.com melalui fawazahmed0/quran-api. Ejaannya mengikuti kebiasaan bahasa Inggris:</p>
<p class="note">aa = a panjang, ee = i panjang, oo = u panjang. Huruf z bisa berarti zai atau dzal (contoh: lazeena dibaca alladziina). Tanda ' dipakai untuk ain atau hamzah.</p>
<p class="note">Tiga salah ketik di data sumber sudah dirapikan (12:34, 12:97, 25:34).</p>
<h2>Catatan penting</h2>
<p class="note">Latin hanya alat bantu. Huruf Latin tidak bisa mewakili semua bunyi huruf Arab dan hukum tajwid. Gunakan untuk membantu, dan tetap belajar membaca teks Arab dengan guru.</p>
<p class="note">File ini belum ditashih oleh Lajnah Pentashihan Mushaf Al-Qur'an (LPMQ). Jika ada ayat yang terasa janggal, cocokkan dengan mushaf cetak.</p>
<h2>Di Xteink (CrossPoint)</h2>
<p class="note">Butuh CrossPoint 1.5.0 atau lebih baru dan font yang punya huruf Arab (lihat panduan di repositori). Tanpa font itu, huruf Arab tampil sebagai kotak.</p>"""

book_id = 'urn:uuid:' + str(uuid.uuid5(uuid.NAMESPACE_URL, 'quran-arab-latin-epub-v1'))
modified = datetime.datetime(2026, 12, 13, 3, 30, 0).strftime('%Y-%m-%dT%H:%M:%SZ')
TITLE = "Al-Qur'an Arab Latin"

nav_items = '\n'.join(f'<li><a href="{f}">{e(l)}</a></li>' for l, f in toc)
nav_xhtml = page('Daftar Isi', '<nav epub:type="toc" id="toc"><h1>Daftar Isi</h1>\n<ol>\n'
                 f'<li><a href="about.xhtml">Tentang edisi ini</a></li>\n{nav_items}\n</ol></nav>')
play, ncx_points = {}, []
for i, (l, f) in enumerate([('Tentang edisi ini', 'about.xhtml')] + toc, start=1):
    play.setdefault(f, len(play) + 1)  # entries sharing a target share playOrder
    ncx_points.append(f'<navPoint id="np{i}" playOrder="{play[f]}"><navLabel><text>{e(l)}</text></navLabel><content src="{f}"/></navPoint>')
ncx = ('<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">\n'
       f'<head><meta name="dtb:uid" content="{book_id}"/><meta name="dtb:depth" content="1"/>'
       '<meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head>\n'
       f'<docTitle><text>{e(TITLE)}</text></docTitle>\n<navMap>\n' + '\n'.join(ncx_points) + '\n</navMap>\n</ncx>\n')

manifest = ['<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
            '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
            '<item id="css" href="style.css" media-type="text/css"/>',
            '<item id="cover-image" href="cover.jpg" media-type="image/jpeg" properties="cover-image"/>',
            '<item id="cover" href="cover.xhtml" media-type="application/xhtml+xml"/>',
            '<item id="about" href="about.xhtml" media-type="application/xhtml+xml"/>']
spine = ['<itemref idref="cover" linear="yes"/>', '<itemref idref="about"/>']
for f in files:
    iid = f['name'][:-6]
    manifest.append(f'<item id="{iid}" href="{f["name"]}" media-type="application/xhtml+xml"/>')
    spine.append(f'<itemref idref="{iid}"/>')

# Primary language is Indonesian (headings, Latin lines) and page direction is LTR,
# so readers such as Kindle do not flip page turns to right-to-left.
opf = ('<?xml version="1.0" encoding="utf-8"?>\n'
       '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="id">\n'
       '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
       f'<dc:identifier id="bookid">{book_id}</dc:identifier>\n<dc:title>{e(TITLE)}</dc:title>\n'
       '<dc:language>id</dc:language>\n<dc:language>ar</dc:language>\n'
       '<dc:creator>Teks Arab: Tanzil Project. Latin: quran411</dc:creator>\n'
       '<dc:rights>Teks Arab Tanzil, CC BY 3.0 (salinan verbatim), tanzil.net</dc:rights>\n'
       f'<meta property="dcterms:modified">{modified}</meta>\n<meta name="cover" content="cover-image"/>\n'
       '</metadata>\n<manifest>\n' + '\n'.join(manifest) + '\n</manifest>\n'
       '<spine toc="ncx" page-progression-direction="ltr">\n' + '\n'.join(spine) + '\n</spine>\n</package>\n')
container = ('<?xml version="1.0" encoding="utf-8"?>\n<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">\n'
             '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>\n</container>\n')

os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
with zipfile.ZipFile(args.out, 'w') as z:
    def w(name, data, compress=zipfile.ZIP_DEFLATED):
        # Fixed timestamps make rebuilds byte-identical.
        zi = zipfile.ZipInfo(name, date_time=(2026, 12, 13, 0, 0, 0))
        zi.external_attr = 0o644 << 16
        z.writestr(zi, data, compress_type=compress)

    w('mimetype', 'application/epub+zip', zipfile.ZIP_STORED)
    w('META-INF/container.xml', container)
    w('OEBPS/content.opf', opf)
    w('OEBPS/toc.ncx', ncx)
    w('OEBPS/nav.xhtml', nav_xhtml)
    w('OEBPS/style.css', CSS)
    w('OEBPS/cover.xhtml', page('Sampul', '<div style="text-align:center"><img src="cover.jpg" '
                                           'alt="Al-Qur\'an Arab Latin" style="max-width:100%;max-height:100%"/></div>'))
    w('OEBPS/about.xhtml', page('Tentang edisi ini', ABOUT))
    w('OEBPS/cover.jpg', open(args.cover, 'rb').read(), zipfile.ZIP_STORED)
    for f in files:
        w('OEBPS/' + f['name'], page(f['title'], '\n'.join(f['parts'])))

print(f'{args.out}: {len(files)} sections, {len(toc)} TOC entries, {os.path.getsize(args.out)} bytes')
