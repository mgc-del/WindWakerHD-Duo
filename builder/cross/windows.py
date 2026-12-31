"""Experimental Windows builder. Run next to the engine folder."""
from pathlib import Path
import os, shutil, sys, tempfile, zipfile, subprocess, plistlib
from compile_game import compile_game
from link import link
sys.path.insert(0, str(Path(__file__).parent.parent))
from validate import validate

PIN = 'd2f72324a8f5ec445aaebfb45d563a3edc6f9d75'
URL = 'https://github.com/cheemu21/kid-with-sister-hd-ios-port.git'
HERE = Path(__file__).resolve().parent

def fetch(src):
    def git(*args):
        return subprocess.check_output(['git', '-C', src, *args], text=True,
            env=dict(os.environ, GIT_TERMINAL_PROMPT='0')).strip()
    src.mkdir()
    git('init', '-q')
    git('fetch', '--depth=1', URL, PIN)
    if git('rev-parse', 'FETCH_HEAD') != PIN:
        raise ValueError('Upstream revision mismatch')
    git('-c','core.autocrlf=false','checkout','-q','FETCH_HEAD','--',
        'tools','runtime/include','android/app/src/main/res/drawable-nodpi')

def tools():
    zig = shutil.which('zig')
    if not zig:
        try:
            import ziglang
            zig = Path(ziglang.__file__).parent / ('zig.exe' if os.name == 'nt' else 'zig')
        except ImportError:
            pass
    if not zig or subprocess.check_output([zig,'version'], text=True).strip() != '0.14.1':
        raise SystemExit('Add Zig 0.14.1 to PATH.')
    lld = shutil.which('ld64.lld') or shutil.which('rust-lld')
    if not lld and shutil.which('rustc'):
        root = Path(subprocess.check_output(['rustc','--print','sysroot'], text=True).strip())
        lld = next((root/'lib/rustlib').glob('*/bin/rust-lld.exe'), None)
    if not lld or not shutil.which('git'):
        raise SystemExit('Install Git and Rust stable with rust-lld, then reopen this app.')
    return Path(zig).resolve(), Path(lld)

def package(kit, src, binary, game, output):
    with zipfile.ZipFile(output, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=1) as ipa:
        prefix = 'Payload/WWHD.app/'
        def add(path, name, mode=0o644):
            item = zipfile.ZipInfo(prefix+name)
            item.create_system = 3
            item.external_attr = (0o100000 | mode) << 16
            item.compress_type = zipfile.ZIP_DEFLATED
            item.file_size = path.stat().st_size
            with path.open('rb') as data, ipa.open(item, 'w') as target:
                shutil.copyfileobj(data, target)
        add(binary, 'WWHD', 0o755)
        for f in sorted((kit/'app').iterdir()):
            add(f, f.name)
        icons = sorted((src/'android/app/src/main/res/drawable-nodpi').glob('*.webp'))
        if not icons:
            raise ValueError('Missing touch resources')
        for f in icons:
            add(f, 'touch/'+f.name)
        if game:
            for part in ('code','content','meta','shadercache'):
                for f in (game/part).rglob('*'):
                    if f.is_file():
                        add(f, 'game/'+f.relative_to(game).as_posix())
    with zipfile.ZipFile(output) as check:
        info = plistlib.loads(check.read(prefix+'Info.plist'))
        if (info['CFBundleExecutable'] != 'WWHD' or check.testzip()
            or check.read(prefix+'WWHD')[:4] != bytes.fromhex('cffaedfe')):
            raise ValueError('Invalid iPhone app')

def build(game, destination, light):
    validate(game)
    if destination.resolve() == game.resolve() or game.resolve() in destination.resolve().parents:
        raise ValueError('Choose an output folder outside your game.')
    if any(p.is_symlink() or getattr(p, 'is_junction', lambda: False)() for p in game.rglob('*')):
        raise ValueError('Select a game copy without links or junctions.')
    kit = HERE/'engine'
    if not (kit/'app/Info.plist').is_file():
        raise SystemExit('Missing engine kit. Extract the complete builder archive.')
    zig, lld = tools()
    with tempfile.TemporaryDirectory(prefix='Duo-') as tmp:
        base = Path(tmp)
        src, gen, obj = base/'src', base/'gen', base/'obj'
        print('Downloading pinned tool sources and touch controls…', flush=True)
        fetch(src)
        print('Recompiling locally…', flush=True)
        subprocess.run([sys.executable,'-X','utf8',src/'tools/recomp/recomp.py',game/'code/cking.rpx',gen], check=True)
        compile_game(zig, src, gen, obj)
        print('Linking and packaging…', flush=True)
        link(lld, kit, sorted(obj.glob('*.o')), base/'WWHD')
        folder = Path(tempfile.mkdtemp(prefix='Wind Waker HD - ',dir=destination))
        partial = folder/'Building.tmp'
        try:
            package(kit, src, base/'WWHD', None if light else game, partial)
            output = folder/('Personal-Light.ipa' if light else 'Personal.ipa')
            partial.rename(output)
        finally:
            partial.unlink(missing_ok=True)
        print('Unsigned IPA ready. Keep private and sign before installing.\n'+str(output))

if __name__ == '__main__':
    build(Path(sys.argv[1]),Path(sys.argv[2]),'--light' in sys.argv[3:])
