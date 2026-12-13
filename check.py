"""Check simple inline Markdown links without making network requests."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


def targets(text):
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        marker = re.match(r' {0,3}(`{3,}|~{3,})', line)
        if marker and not fence:
            fence = marker[1]
            continue
        if fence:
            if line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                fence = None
            continue
        for raw in re.findall(r'\]\(([^()\s]+)\)', line):
            url = urlsplit(raw)
            if url.path and not (url.scheme or url.netloc or url.path.startswith('/')):
                yield number, unquote(url.path)


if __name__ == '__main__':
    if sys.argv[1:] == ['--test']:
        sample = '[a](a%20b.md#top) [web](https://example.org)\n~~~\n[x](x)\n~~~\n![b](b.png)'
        assert list(targets(sample)) == [(1, 'a b.md'), (5, 'b.png')]
        print('OK')
    elif len(sys.argv) > 1:
        missing = False
        for doc in map(Path, sys.argv[1:]):
            for line, target in targets(doc.read_text(encoding='utf8')):
                if not (doc.parent / target).exists():
                    print(f'{doc}:{line}: missing {target}')
                    missing = True
        sys.exit(int(missing))
    else:
        sys.exit('Usage: python check.py FILE.md ... | --test')
