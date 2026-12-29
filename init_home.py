#!/usr/bin/env python3

import argparse
import os
import sys
from pathlib import Path


def find_repo_root() -> Path:
    root = Path(__file__).resolve().parent

    if not (root / "home").is_dir():
        raise RuntimeError("missing home/ directory")

    return root


def install_home(repo_home: Path, target_home: Path, dry_run: bool) -> None:
    repo_home = repo_home.resolve()
    target_home = target_home.expanduser().resolve()

    if not repo_home.is_dir():
        raise RuntimeError(f"source directory does not exist: {repo_home}")

    created = 0
    skipped = 0
    conflicts = 0

    for source in sorted(repo_home.rglob("*")):
        if not source.is_file() and not source.is_symlink():
            continue

        relative = source.relative_to(repo_home)
        destination = target_home / relative

        if destination.is_symlink():
            if destination.resolve() == source.resolve():
                print(f"  OK      {destination}")
                skipped += 1
                continue

            print(f"  conflict! {destination} (different symlink)")
            conflicts += 1
            continue

        if destination.exists():
            print(f"  conflict! {destination} (already exists)")
            conflicts += 1
            continue

        print(f"  link:    {destination} -> {source}")

        if not dry_run:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.symlink_to(source)

        created += 1

    print(f"\nlinked:    {created}")
    print(f"unchanged: {skipped}")
    print(f"conflicts: {conflicts}")

    if dry_run:
        print("dry run: no changes made")

    if conflicts:
        sys.exit(1)



def main() -> None:
    parser = argparse.ArgumentParser(
        description="symlink files from dotfiles' home/ into $HOME"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="show what would happen without making changes",
    )

    args = parser.parse_args()

    repo_root = find_repo_root()

    print(f"repository: {repo_root}")
    print(f"home:       {Path.home()}")
    print()

    install_home(
        repo_home=repo_root / "home",
        target_home=Path.home(),
        dry_run=args.dry_run,
    )



if __name__ == "__main__":
    main()

