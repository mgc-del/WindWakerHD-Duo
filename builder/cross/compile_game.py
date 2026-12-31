"""Experimental native cross-compilation step. No Apple SDK input."""
import concurrent.futures
import os
from pathlib import Path
import subprocess
import sys

def compile_game(zig, src, generated, out):
    includes = Path(__file__).resolve().parent / 'include'
    resource = zig.parent / 'lib' / 'include'
    if not (resource / 'stdint.h').exists():
        raise SystemExit('Select the Zig 0.14.1 executable with its lib directory.')
    out.mkdir(exist_ok=False, parents=True)
    flags = [zig, 'clang', '-target', 'arm64-apple-ios16.0', '-ffreestanding',
             '-nostdinc', '-isystem', resource, '-I', includes, '-I', src/'runtime/include',
             '-I', generated, '-O3', '-std=gnu11', '-ffp-contract=off',
             '-fno-strict-aliasing', '-mcpu=apple-a12', '-c']
    units = sorted(generated.glob('code_*.c')) + [generated/'imports.c', generated/'table.c']
    def compile_one(unit):
        subprocess.run(flags + [unit, '-o', out / (unit.stem+'.o')], check=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(6, os.cpu_count() or 2)) as pool:
        for i, _ in enumerate(pool.map(compile_one, units), 1):
            print(f'Compiled {i}/{len(units)}', flush=True)

if __name__ == '__main__':
    compile_game(*(Path(arg).resolve() for arg in sys.argv[1:]))
