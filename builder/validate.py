import sys
from pathlib import Path
from xml.etree import ElementTree

def validate(game):
    try:
        title = ElementTree.parse(game / 'meta/meta.xml').findtext('title_id', '').strip()
        if title != '0005000010143500':
            raise SystemExit('Select the US Wii U release (0005000010143500).')
        if not (game / 'code/cking.rpx').stat().st_size or not any((game / 'content').iterdir()):
            raise SystemExit('The selected game is incomplete.')
        for part in ('code', 'content', 'meta', 'shadercache'):
            folder = game / part
            if folder.is_symlink() or any(p.is_symlink() for p in folder.rglob('*')):
                raise SystemExit('Use an extracted copy without symbolic links.')
    except (OSError, ElementTree.ParseError):
        raise SystemExit('Expected code/cking.rpx, content and meta/meta.xml in the game folder.')

if __name__ == '__main__':
    validate(Path(sys.argv[1]))
