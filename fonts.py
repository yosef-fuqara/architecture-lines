"""Self-hosted fonts (no request to Google): Inter Tight for Latin and Cyrillic, Heebo for Hebrew,
Readex Pro for Arabic. unicode-range lets the browser download only the pieces a page uses."""
import re, shutil

FONTS = {  # package: (weights, subsets)
    'inter-tight': (['400', '500'], ['latin', 'latin-ext', 'cyrillic', 'cyrillic-ext']),
    'heebo': (['400', '500'], ['hebrew', 'latin']),
    'readex-pro': (['300', '400'], ['arabic', 'latin']),
}
BLOCK = re.compile(r'/\* ([\w-]+) \*/\s*(@font-face \{.*?\})', re.S)


def write(out):
    css = []
    for pkg, (weights, subsets) in FONTS.items():
        for w in weights:
            src = open(f'node_modules/@fontsource/{pkg}/{w}.css').read()
            for name, block in BLOCK.findall(src):
                sub = name[len(pkg) + 1:-len(f'-{w}-normal')]
                if sub not in subsets: continue
                f = f'{name}.woff2'
                shutil.copy(f'node_modules/@fontsource/{pkg}/files/{f}', f'{out}/{f}')
                block = re.sub(r'src: [^;]+;', f"src: url(./{f}) format('woff2');", block)
                css.append(block)
    open(f'{out}/fonts.css', 'w').write('\n'.join(css) + '\n')
