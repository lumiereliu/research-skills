from pathlib import Path
import os, re, argparse, subprocess, tempfile

ROOT = Path(__file__).resolve().parent
NAMES = ("ab-research-ideas", "bestpaper-writing", "insightpro", "save-idea")


def link(src, dst):
    if os.name == "nt":
        # Junctions work without Administrator or Developer Mode on local NTFS.
        subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                        "$ErrorActionPreference='Stop'; New-Item -ItemType Junction "
                        "-Path $env:RS_DST -Target $env:RS_SRC | Out-Null"],
                       env=dict(os.environ, RS_SRC=str(src), RS_DST=str(dst)), check=True)
    else:
        dst.symlink_to(src, target_is_directory=True)


def install(base, backup=False, check=False):
    pending = []
    for name in NAMES:
        src = ROOT / "skills" / name
        dst = base / name
        policy = (src / "agents/openai.yaml").read_text(encoding="utf-8")
        if (not (src / "SKILL.md").is_file() or
                not re.search(r"(?m)^policy:\s*\n  allow_implicit_invocation: false\s*$", policy)
                or policy.count("allow_implicit_invocation:") != 1):
            raise SystemExit(f"Invalid skill or policy: {name}")
        if dst.exists() and dst.samefile(src):
            print("OK", name)
            continue
        if check:
            raise SystemExit(f"Missing or different: {dst}")
        exists = os.path.lexists(dst)
        if exists and not backup:
            raise SystemExit(f"Already exists: {dst}. Review first, then use --backup.")
        if exists and (dst.is_symlink() or dst.resolve() != base.resolve() / name or not dst.is_dir()):
            raise SystemExit(f"Inspect existing link/file manually: {dst}")
        pending.append((src, dst, exists))
    if not pending:
        return
    base.mkdir(parents=True, exist_ok=True)
    saved = None
    changes = []
    try:
        for src, dst, exists in pending:
            old = None
            if exists:
                if saved is None:
                    saved = Path(tempfile.mkdtemp(prefix="research-skills-backup-", dir=base.parent))
                    print("Backup:", saved)
                old = saved / dst.name
                dst.rename(old)
            changes.append((src, dst, old))
            link(src, dst)
            if not dst.samefile(src):
                raise OSError(f"Link verification failed: {dst}")
            print("Linked", dst)
    except BaseException:
        for src, dst, old in reversed(changes):
            if dst.exists() and dst.samefile(src):
                if dst.is_symlink():
                    dst.unlink()
                elif os.name == "nt":
                    dst.rmdir()  # Remove only the junction, never its target.
            if old and not os.path.lexists(dst):
                old.rename(dst)
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Link research skills into your user profile.")
    parser.add_argument("--backup", action="store_true", help="Move existing skill folders to a backup first")
    parser.add_argument("--check", action="store_true", help="Verify installation without changing files")
    parser.add_argument("--target", type=Path, default=Path.home()/".agents"/"skills")
    args = parser.parse_args()
    install(args.target.expanduser().absolute(), args.backup, args.check)
