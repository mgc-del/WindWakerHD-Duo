"""Run on a Mac with the local/engine.XXXXXX folder printed by make-kit.sh."""
from pathlib import Path
import re, sys, zipfile

repo = Path(__file__).resolve().parents[2]
src = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]).resolve()
kit = src/'engine'
files = {}
for name in ['compile_game.py', 'link.py', 'windows.py', 'Launch.cmd', 'launcher.py']:
    files[name] = repo/'builder/cross'/name
for name in ['math.h', 'TargetConditionals.h', 'string.h']:
    files['include/'+name] = repo/'builder/cross/include'/name
files['validate.py'] = repo/'builder/validate.py'
files['README.md'] = repo/'builder/WINDOWS.md'
for name in ['LICENSE','CREDITS.md']:
    files[name] = repo/name
for lib in ['cemu','fmt','metal-cpp','zstd']:
    for path in (src/'source/runtime/third_party'/lib).glob('LICENSE*'):
        files['licenses/'+lib+'/'+path.name] = path
for path in kit.rglob('*'):
    if not path.is_file(): continue
    name = path.relative_to(kit).as_posix()
    if not re.fullmatch(r'(objects/(?:[0-9]{3}-[\w.-]+|availability)\.o|stubs/[\w+]+\.tbd|lib(cemu_latte|zstd_dec)\.a|app/(Info\.plist|Assets\.car|AppIcon[\w@~]+\.png))', name):
        raise ValueError(name)
    files['engine/'+name] = path
if not (kit/'objects/availability.o').is_file() or (src/'runtime/libgamecode.a').exists():
    raise ValueError('Use a clean engine-only build')
with zipfile.ZipFile(out, 'x', zipfile.ZIP_DEFLATED) as z:
    for name, path in sorted(files.items()):
        data = path.read_bytes()
        if path.is_symlink() or any(x in data for x in (b'/Users/',b'/private/var/',b'PRIVATE KEY', b'mobileprovision')):
            raise ValueError(name)
        if name.endswith('.cmd'):
            data = data.replace(b'\r\n', b'\n').replace(b'\n',b'\r\n')
        z.writestr('DuoBuilder/'+name, data)
