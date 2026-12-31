"""Link game objects and the precompiled iOS runtime using LLVM's Mach-O linker."""
from pathlib import Path
import subprocess
import tempfile

def link(lld, kit, objects, output):
    files = [*sorted((kit/'objects').glob('*.o')), *objects,
             kit/'libcemu_latte.a', kit/'libzstd_dec.a', *sorted((kit/'stubs').glob('*.tbd'))]
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        listing = Path(tmp)/'objects.txt'
        listing.write_bytes(''.join(p.resolve().as_posix()+'\n' for p in files).encode('utf-8'))
        args = [lld]
        if Path(lld).stem == 'rust-lld':
            args.extend(['-flavor', 'darwin'])
        subprocess.run(args + ['-arch','arm64','-platform_version','ios','16.0','16.0',
            '-ignore_auto_link','-no_adhoc_codesign','-filelist', listing, '-o', output], check=True)
