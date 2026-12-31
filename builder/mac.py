"""Private build runner shared by the app and its smoke test."""
import os
import plistlib
import shutil
import signal
import subprocess as sp
import sys
import tempfile
import zipfile
from pathlib import Path
from validate import validate

ROOT = Path(__file__).resolve().parents[1]

def build(source, destination, light):
    image = source.is_file()
    if image:
        if source.suffix.lower() not in ('.wud', '.wux') or not source.stat().st_size:
            raise SystemExit('Choose an extracted US game folder or a WUD / WUX file.')
        try:
            import Crypto.Cipher.AES
        except ImportError:
            raise SystemExit('Disc images require pycryptodome in the selected Python. You can also choose an extracted folder.')
    else:
        validate(source)
    for name in ('git', 'cmake', 'xcrun', 'make', 'codesign', 'ditto', 'zip'):
        if not shutil.which(name):
            raise SystemExit('Missing tool: ' + name + '. Install Xcode and CMake, then reopen the builder.')
    if sp.run(['xcrun','--sdk','iphoneos','--show-sdk-path'], stdout=sp.DEVNULL).returncode:
        raise SystemExit('Open full Xcode and install the iOS platform first.')
    if not destination.is_dir():
        raise SystemExit('Choose an existing output folder.')
    with tempfile.TemporaryDirectory(prefix='DuoBuild-') as scratch:
        if shutil.disk_usage(scratch).free < (8 if image else 5) * 1024**3:
            raise SystemExit('Free more space on your startup disk before building.')
        env = dict(os.environ, DUO_RUNS=scratch, PYTHON=sys.executable, GIT_TERMINAL_PROMPT='0')
        cmd = ['/bin/bash', str(ROOT/'build.sh'), '--image' if image else '--game', str(source)]
        if light:
            cmd.append('--light')
        print('Fetching pinned source…', flush=True)
        child = sp.Popen(cmd, cwd=scratch, env=env, start_new_session=True)
        def stop(*_):
            if child.poll() is None:
                os.killpg(child.pid, signal.SIGTERM)
                child.wait()
            raise SystemExit('Build cancelled.')
        previous = signal.signal(signal.SIGTERM, stop)
        try:
            if child.wait():
                raise SystemExit('Build failed. Check the log above.')
        finally:
            signal.signal(signal.SIGTERM, previous)
        ipa, = Path(scratch).glob('run.*/Personal.ipa')
        print('Verifying IPA…', flush=True)
        with zipfile.ZipFile(ipa) as z:
            app = 'Payload/WWHD.app/'
            info = plistlib.loads(z.read(app+'Info.plist'))
            if (info['CFBundleIdentifier'] != 'org.duoports.windwakerhd'
                or z.getinfo(app+info['CFBundleExecutable']).file_size == 0
                or (app+'game/code/cking.rpx' in z.namelist()) == light
                or z.testzip() is not None):
                raise SystemExit('IPA verification failed.')
        folder = Path(tempfile.mkdtemp(prefix='Wind Waker HD - ', dir=destination))
        output = folder / ('Personal-Light.ipa' if light else 'Personal.ipa')
        with tempfile.NamedTemporaryFile(dir=folder, delete=False) as stage:
            try:
                with ipa.open('rb') as f:
                    shutil.copyfileobj(f, stage)
                stage.close()
                os.rename(stage.name, output)
            finally:
                Path(stage.name).unlink(missing_ok=True)
        print('OUTPUT=' + str(output), flush=True)

if __name__ == '__main__':
    try:
        build(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]=='light')
    except (OSError, zipfile.BadZipFile, KeyError, ValueError) as e:
        raise SystemExit(str(e))
