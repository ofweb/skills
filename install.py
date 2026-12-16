#!/usr/bin/env python3
"""Install, check, or uninstall this repository's skills for Silt."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import sys


REPO_ROOT = Path(__file__).resolve().parent
MIN_PYTHON = (3, 10)


def discover_skills(repo_root: Path = REPO_ROOT) -> list[Path]:
    return sorted(
        path.parent
        for path in repo_root.glob("*/SKILL.md")
        if path.is_file() and not path.parent.name.startswith(".")
    )


def symlink_target(link: Path) -> Path:
    raw = link.readlink()
    if not raw.is_absolute():
        raw = link.parent / raw
    return Path(os.path.normpath(str(raw)))


def points_into_repo(link: Path, repo_root: Path) -> bool:
    try:
        target = symlink_target(link)
    except OSError:
        return False
    repo = Path(os.path.normpath(str(repo_root.resolve())))
    try:
        target.relative_to(repo)
    except ValueError:
        return False
    return True


def is_same_link(link: Path, expected: Path) -> bool:
    if not link.is_symlink():
        return False
    return symlink_target(link) == Path(os.path.normpath(str(expected.resolve())))


def resolve_destinations(
    args: argparse.Namespace, home: Path | None = None
) -> tuple[Path, Path | None]:
    user_home = home or Path.home()
    if args.target:
        skills_dir = Path(args.target).expanduser()
        bin_dir = (
            Path(args.bin_dir).expanduser()
            if args.bin_dir
            else None
        )
        return skills_dir, bin_dir
    if args.project:
        subdir = ".agents/skills" if args.agents else ".silt/skills"
        skills_dir = Path(args.project).expanduser() / subdir
        bin_dir = Path(args.bin_dir).expanduser() if args.bin_dir else None
        return skills_dir, bin_dir
    skills_dir = user_home / ".agents" / "skills"
    if args.no_prose_check:
        bin_dir = None
    elif args.bin_dir:
        bin_dir = Path(args.bin_dir).expanduser()
    else:
        bin_dir = user_home / ".local" / "bin"
    return skills_dir, bin_dir


def link_entry(
    destination: Path,
    source: Path,
    repo_root: Path,
    *,
    force: bool = False,
) -> tuple[str, str | None]:
    """Create or verify a symlink. Returns (status, error_message)."""
    if is_same_link(destination, source):
        return "ok", None
    if destination.exists() or destination.is_symlink():
        if destination.is_symlink() and (points_into_repo(destination, repo_root) or force):
            destination.unlink()
        else:
            kind = "symlink to another target" if destination.is_symlink() else "existing file or directory"
            return "conflict", f"{destination}: refusing to overwrite {kind}"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.symlink_to(source)
    return "linked", None


def prune_stale_skills(
    skills_dir: Path, valid_names: set[str], repo_root: Path
) -> list[str]:
    removed: list[str] = []
    if not skills_dir.is_dir():
        return removed
    for entry in sorted(skills_dir.iterdir()):
        if not entry.is_symlink():
            continue
        if not points_into_repo(entry, repo_root):
            continue
        if entry.name not in valid_names or not entry.exists():
            entry.unlink()
            removed.append(entry.name)
    return removed


def find_stale_skills(
    skills_dir: Path, valid_names: set[str], repo_root: Path
) -> list[str]:
    stale: list[str] = []
    if not skills_dir.is_dir():
        return stale
    for entry in sorted(skills_dir.iterdir()):
        if not entry.is_symlink():
            continue
        if not points_into_repo(entry, repo_root):
            continue
        if entry.name not in valid_names or not entry.exists():
            stale.append(entry.name)
    return stale


def path_contains(directory: Path, env_path: str | None = None) -> bool:
    raw = os.environ.get("PATH", "") if env_path is None else env_path
    target = os.path.normpath(str(directory.expanduser().resolve()))
    for entry in raw.split(os.pathsep):
        if not entry:
            continue
        if os.path.normpath(str(Path(entry).expanduser().resolve())) == target:
            return True
    return False


def do_install(
    skills_dir: Path,
    bin_dir: Path | None,
    *,
    repo_root: Path = REPO_ROOT,
    force: bool = False,
) -> int:
    skills = discover_skills(repo_root)
    valid_names = {skill.name for skill in skills}
    skills_dir.mkdir(parents=True, exist_ok=True)

    linked: list[str] = []
    unchanged: list[str] = []
    errors: list[str] = []

    for skill in skills:
        status, error = link_entry(
            skills_dir / skill.name, skill, repo_root, force=force
        )
        if status == "linked":
            linked.append(skill.name)
        elif status == "ok":
            unchanged.append(skill.name)
        elif error:
            errors.append(error)

    pruned = prune_stale_skills(skills_dir, valid_names, repo_root)

    prose_source = repo_root / "concise-prose" / "prose-check"
    prose_status: str | None = None
    if bin_dir is not None and prose_source.is_file():
        prose_status, error = link_entry(
            bin_dir / "prose-check", prose_source, repo_root, force=force
        )
        if error:
            errors.append(error)

    print(f"Skills directory: {skills_dir}")
    if linked:
        print(f"Linked ({len(linked)}): {', '.join(linked)}")
    if unchanged:
        print(f"Up to date ({len(unchanged)}): {', '.join(unchanged)}")
    if pruned:
        print(f"Pruned stale links ({len(pruned)}): {', '.join(pruned)}")

    if bin_dir is not None and prose_status in {"linked", "ok"}:
        verb = "Linked" if prose_status == "linked" else "Up to date"
        print(f"{verb} prose-check: {bin_dir / 'prose-check'}")
        if not path_contains(bin_dir):
            print(f"Note: add {bin_dir} to PATH to run prose-check directly.")

    if sys.version_info < MIN_PYTHON:
        print(
            f"Warning: Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+ is required for workflow-document-check.",
            file=sys.stderr,
        )
    if shutil.which("vale") is None:
        print(
            "Warning: vale is not on PATH. Install Vale to use prose-check.",
            file=sys.stderr,
        )

    for error in errors:
        print(f"Error: {error}", file=sys.stderr)
    return 1 if errors else 0


def do_uninstall(
    skills_dir: Path,
    bin_dir: Path | None,
    *,
    repo_root: Path = REPO_ROOT,
) -> int:
    removed: list[str] = []
    if skills_dir.is_dir():
        for entry in sorted(skills_dir.iterdir()):
            if entry.is_symlink() and points_into_repo(entry, repo_root):
                entry.unlink()
                removed.append(entry.name)

    prose_removed = False
    if bin_dir is not None:
        prose_link = bin_dir / "prose-check"
        if prose_link.is_symlink() and points_into_repo(prose_link, repo_root):
            prose_link.unlink()
            prose_removed = True

    if removed:
        print(f"Removed skills ({len(removed)}) from {skills_dir}: {', '.join(removed)}")
    else:
        print(f"No installed skills from this repo found in {skills_dir}.")
    if prose_removed and bin_dir is not None:
        print(f"Removed prose-check: {bin_dir / 'prose-check'}")
    return 0


def do_check(
    skills_dir: Path,
    bin_dir: Path | None,
    *,
    repo_root: Path = REPO_ROOT,
) -> int:
    skills = discover_skills(repo_root)
    valid_names = {skill.name for skill in skills}
    problems: list[str] = []

    for skill in skills:
        dest = skills_dir / skill.name
        if not is_same_link(dest, skill):
            if dest.exists() or dest.is_symlink():
                problems.append(f"{dest} does not point to {skill}")
            else:
                problems.append(f"missing skill link: {dest}")

    for stale in find_stale_skills(skills_dir, valid_names, repo_root):
        problems.append(f"stale skill link: {skills_dir / stale}")

    prose_source = repo_root / "concise-prose" / "prose-check"
    if bin_dir is not None and prose_source.is_file():
        prose_link = bin_dir / "prose-check"
        if not is_same_link(prose_link, prose_source):
            problems.append(f"prose-check is not linked at {prose_link}")
        elif not path_contains(bin_dir):
            problems.append(f"{bin_dir} is not on PATH")

    if sys.version_info < MIN_PYTHON:
        problems.append(
            f"Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+ required; found {sys.version.split()[0]}"
        )
    if shutil.which("vale") is None:
        problems.append("vale is not on PATH")

    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        return 1

    print(f"OK: {len(skills)} skills installed in {skills_dir}.")
    if bin_dir is not None:
        print(f"OK: prose-check linked at {bin_dir / 'prose-check'}.")
    print("OK: vale and Python 3.10+ available.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Install this repository's skills for Silt."
    )
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument(
        "--project",
        metavar="DIR",
        help="Install into a project's .silt/skills (or .agents/skills with --agents).",
    )
    scope.add_argument(
        "--target",
        metavar="DIR",
        help="Install skills into an explicit directory.",
    )
    parser.add_argument(
        "--agents",
        action="store_true",
        help="With --project, install into .agents/skills instead of .silt/skills.",
    )
    parser.add_argument(
        "--bin-dir",
        metavar="DIR",
        help="Directory for the prose-check symlink (default: ~/.local/bin for user-wide installs).",
    )
    parser.add_argument(
        "--no-prose-check",
        action="store_true",
        help="Skip linking prose-check for user-wide installs.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Replace existing symlinks pointing elsewhere (never overwrites real files or directories).",
    )
    action = parser.add_mutually_exclusive_group()
    action.add_argument(
        "--check",
        action="store_true",
        help="Check installation and prerequisites without changing files.",
    )
    action.add_argument(
        "--uninstall",
        action="store_true",
        help="Remove symlinks created from this repository.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.agents and not args.project:
        parser.error("--agents requires --project")

    skills_dir, bin_dir = resolve_destinations(args)
    if args.check:
        return do_check(skills_dir, bin_dir)
    if args.uninstall:
        return do_uninstall(skills_dir, bin_dir)
    return do_install(skills_dir, bin_dir, force=args.force)


if __name__ == "__main__":
    raise SystemExit(main())
