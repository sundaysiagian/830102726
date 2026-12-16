"""Write slide files for the Slides artifact from short body snippets (header, tabs and footer are shared)."""
import pathlib
import sys
import importlib

ROOT = pathlib.Path('/mnt/user-data/outputs/artifacts/79db4f6f-0b69-46f1-87a3-e0cc0c772800/project/slides')
TABS = ['Penelusuran', 'Spesifikasi', 'Verifikasi', 'Konsep', 'Desain', 'Jadwal', 'Kesimpulan', 'Lampiran']


def tabs(on):
    return '<div class="tabs">' + ''.join(f'<p class="tab{" on" if t == on else ""}">{t}</p>' for t in TABS) + '</div>'


def slide(sid, tab, num, label, title, body, src, notes, extra_class=''):
    cls = f' class="{extra_class}"' if extra_class else ''
    return (f'<section id="{sid}"{cls} lang="id">\n<div class="bar"></div>\n{tabs(tab)}\n'
            f'<p class="eyebrow"><span class="num">{num}</span>   {label}</p>\n'
            f'<h2 class="title">{title}</h2>\n<div class="body">\n{body.strip()}\n</div>\n'
            f'<p class="src">{src}</p>\n<p class="pg"></p>\n<aside>{notes.strip()}</aside>\n</section>\n')


if __name__ == '__main__':
    mod = importlib.import_module(sys.argv[1])
    ROOT.mkdir(parents=True, exist_ok=True)
    for s in mod.SLIDES:
        html = slide(**s)
        assert html.count('<section') == 1
        (ROOT / f'{s["sid"]}.html').write_text(html)
        print(s['sid'], len(html))
