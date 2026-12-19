import re
from pathlib import Path

"""
`make bip-shrincs` writes the specification to `bips/bip-0363.md`, beside an
asset directory `bips/bip-0363/` which holds the files it links to. This
script rewires every link to point to `bips/bip-0363/...` so the links
resolve from the location of the packaged specification.
Only relative links to packaged files are rewritten and checked.

Run from the repository root.
"""

PACKAGED_DIRS = ('img', 'impl', 'docs')
BIP_DIR = 'bip-0363'
SPEC_PATH = Path('bips') / f'{BIP_DIR}.md'

regex_link = re.compile(
  r'(?P<open>]\(|(?:src|href)=")'
  r'(?P<dot>\./)?'
  r'(?P<dir>%s)/'
  # Check simple filenames without changing how other links are rewritten.
  r'(?:(?P<file>[\w./-]+)(?=[)"?#]))?' % '|'.join(PACKAGED_DIRS))


def rewire(markdown: str) -> str:
  def replace_link(match: re.Match[str]) -> str:
    prefix = f'{BIP_DIR}/{match["dir"]}/'
    filename = match["file"] or ""
    if filename and not (SPEC_PATH.parent / prefix / filename).is_file():
      raise SystemExit(f'{SPEC_PATH}: missing linked file {prefix}{filename}')
    return f'{match["open"]}{match["dot"] or ""}{prefix}{filename}'

  return regex_link.sub(replace_link, markdown)


markdown = SPEC_PATH.read_text(encoding='utf-8')
SPEC_PATH.write_text(rewire(markdown), encoding='utf-8')
