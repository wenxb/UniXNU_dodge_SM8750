#!/usr/bin/env python3
"""Build the baseline macOS 27 weak fallback archive for dodge."""

import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DEVICE = Path(os.environ.get('UNIXNU_DEVICE') or ROOT.parent)
OUT = ROOT / 'build/dodge-macos27-baseline'
SOURCE = DEVICE / 'drivers/DodgeMacOS27Baseline/Baseline.c'
OBJECT = OUT / 'DodgeMacOS27Baseline.o'
ARCHIVE = OUT / 'libDodgeMacOS27Baseline.a'


def run(args):
    argv = [str(item) for item in args]
    print('+ ' + ' '.join(argv), flush=True)
    subprocess.run(argv, cwd=ROOT, check=True, env=dict(os.environ, ZERO_AR_DATE='1'))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    run(['xcrun', 'clang', '-target', os.environ.get('DARWIN_TRIPLE', 'arm64e-apple-ios27.0'),
         '-mkernel', '-O2', '-ffreestanding', '-fno-exceptions', '-fno-rtti', '-std=c17',
         '-Wall', '-Wextra', '-Werror', '-c', SOURCE, '-o', OBJECT])
    ARCHIVE.unlink(missing_ok=True)
    run(['xcrun', 'ar', 'rcs', ARCHIVE, OBJECT])
    print(f'baseline archive: {ARCHIVE}')


if __name__ == '__main__':
    main()
