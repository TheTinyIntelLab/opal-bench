# SPDX-License-Identifier: GPL-3.0-only
"""Check a SHA-256 inventory of all paths in the Git index except the inventory itself."""

import argparse
import subprocess

from tracks.governance import ROOT, require, sha256

INVENTORY = "SHA256SUMS.txt"


def render_inventory(root=ROOT):
    paths = subprocess.check_output(["git", "ls-files", "--cached", "-z"], cwd=root)
    names = paths.decode("utf-8").split("\0")
    return "".join(f"{sha256(root / name)}  ./{name}\n"
                   for name in sorted(set(names) - {"", INVENTORY}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write the inventory after staging the intended paths")
    args = parser.parse_args()
    try:
        inventory = ROOT / INVENTORY
        expected = render_inventory().encode("utf-8")
        if args.write:
            inventory.write_bytes(expected)
        else:
            require(inventory.read_bytes() == expected, "SHA256SUMS.txt differs from the checkout or index paths")
            print(f"Verified {expected.count(bytes([10]))} tracked file SHA-256 digests.")
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
