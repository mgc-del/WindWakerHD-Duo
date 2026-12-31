"""Export an engine-only kit from a clean WWHD_IOS_NO_GAME build."""
from pathlib import Path
import collections, re, shutil, subprocess, sys

def export(build, out):
    if 'WWHD_IOS_NO_GAME:BOOL=ON' not in (build/'CMakeCache.txt').read_text():
        raise SystemExit('Requires a dedicated shell build.')
    app = build/'WWHD.app'
    (out/'app').mkdir(parents=True)
    for name in ['Assets.car', 'Info.plist', 'AppIcon60x60@2x.png', 'AppIcon76x76@2x~ipad.png']:
        shutil.copyfile(app/name, out/'app'/name)
    (out/'objects').mkdir()
    for idx, path in enumerate(sorted((build/'CMakeFiles/wwhd.dir/runtime').rglob('*.o'))):
        shutil.copyfile(path, out/'objects'/f'{idx:03}-{path.name}')
    for name in ['libcemu_latte.a', 'libzstd_dec.a']:
        shutil.copyfile(build/name, out/name)
    # Use just the system library names and symbol references of the shell.
    def read(*cmd):
        return subprocess.check_output([*cmd, app/'WWHD'], text=True).splitlines()
    libs = {}
    for line in read('otool','-L')[1:]:
        path = line.strip().split(' ')[0]
        if not path.startswith(('/usr/lib/', '/System/Library/Frameworks/')):
            raise ValueError(path)
        libs[Path(path).name.split('.')[0]] = path
    symbols = collections.defaultdict(set)
    for line in read('nm','-um'):
        m = re.search(r'external (\S+) \(from ([^)]+)\)', line)
        if not m:
            raise ValueError(line)
        symbols[m[2]].add(m[1])
    (out/'stubs').mkdir()
    for lib in sorted(symbols):
        syms = ', '.join("'" + sym + "'" for sym in sorted(symbols[lib]))
        (out/'stubs'/(lib+'.tbd')).write_text(
            "--- !tapi-tbd\ntbd-version: 4\ntargets: [ arm64-ios ]\n"
            f"install-name: '{libs[lib]}'\nexports:\n  - targets: [ arm64-ios ]\n"
            f"    symbols: [ {syms} ]\n...\n")

if __name__ == '__main__':
    export(Path(sys.argv[1]), Path(sys.argv[2]))
    subprocess.run(['xcrun','--sdk','iphoneos','clang','-target','arm64-apple-ios16.0','-O2',
                    '-c', Path(__file__).with_name('availability.m'), '-o',
                    Path(sys.argv[2])/'objects/availability.o'], check=True)
