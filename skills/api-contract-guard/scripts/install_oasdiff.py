#!/usr/bin/env python3
"""Explicitly download and verify the pinned official oasdiff binary."""

import argparse
import hashlib
import io
from pathlib import Path
import platform
import tarfile
from urllib.request import Request, urlopen

VERSION = '1.38.0'
CHECKSUMS = {
    'windows': '4509a5d838849ab39c759b6ed95a0b9193b80a69e55b88c6c9e72d7bde21bbcf',
    'linux': '613037fd6a1d3362a1b742d6d86c338c0eb5ab3511f4942ce3948e78720ea2da',
}


def extract_binary(data, system):
    if system not in CHECKSUMS or hashlib.sha256(data).hexdigest() != CHECKSUMS[system]:
        raise ValueError('Official release archive checksum mismatch')
    name = 'oasdiff.exe' if system == 'windows' else 'oasdiff'
    with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as archive:
        members = [item for item in archive.getmembers() if Path(item.name).name == name and item.isfile()]
        if len(members) != 1:
            raise ValueError('Release must contain exactly one regular executable')
        return name, archive.extractfile(members[0]).read()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    args = parser.parse_args()
    system = platform.system().lower()
    if system not in CHECKSUMS or platform.machine().lower() not in ['amd64', 'x86_64']:
        parser.error('Automatic bootstrap supports Windows/Linux x64; install oasdiff manually on other platforms')
    url = f'https://github.com/oasdiff/oasdiff/releases/download/v{VERSION}/oasdiff_{VERSION}_{system}_amd64.tar.gz'
    try:
        with urlopen(Request(url, headers={'User-Agent': 'api-contract-guard'}), timeout=60) as response:
            data = response.read(64*1024*1024+1)
        if len(data) > 64*1024*1024:
            raise ValueError('Unexpectedly large release archive')
        name, binary = extract_binary(data, system)
        args.directory.mkdir(parents=True, exist_ok=True)
        target = args.directory/name
        with target.open('xb') as stream:
            stream.write(binary)
        target.chmod(target.stat().st_mode | 0o111)
        print(target.resolve())
    except (OSError, ValueError, tarfile.TarError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
