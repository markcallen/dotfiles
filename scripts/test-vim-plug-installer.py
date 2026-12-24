#!/usr/bin/env python3
"""Exercise Vim plugin installation and update without touching the operator's home."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parent.parent
RUNNER = ROOT / "scripts" / "run-vim-plug.sh"


def run(args, *, cwd=None, env=None, check=True):
    result = subprocess.run(
        args, cwd=str(cwd) if cwd else None, env=env, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30,
    )
    if check and result.returncode:
        raise AssertionError("Command failed: {}\n{}".format(args, result.stderr))
    return result


def main():
    with tempfile.TemporaryDirectory(prefix="dotfiles-vim-plug-") as temporary:
        temporary = Path(temporary)
        home = temporary / "home"
        (home / ".vim" / "autoload").mkdir(parents=True)
        shutil.copy2(ROOT / "vim" / "autoload" / "plug.vim", home / ".vim" / "autoload" / "plug.vim")
        remote = temporary / "remote.git"
        seed = temporary / "seed"
        seed.mkdir()
        run(["git", "init", "--bare", str(remote)])
        run(["git", "init", str(seed)])
        run(["git", "-C", str(remote), "symbolic-ref", "HEAD", "refs/heads/main"])
        plugin = seed / "plugin" / "test.vim"
        plugin.parent.mkdir()
        plugin.write_text("let g:dotfiles_vim_plug_test = 1\n", encoding="utf-8")
        run(["git", "add", "plugin/test.vim"], cwd=seed)
        run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
             "commit", "-m", "first"], cwd=seed)
        run(["git", "remote", "add", "origin", str(remote)], cwd=seed)
        run(["git", "push", "origin", "HEAD:main"], cwd=seed)

        (home / ".vimrc").write_text(
            "set nocompatible\ncall plug#begin('~/.vim/plugged')\n"
            "Plug 'file://{}'\ncall plug#end()\n".format(remote), encoding="utf-8",
        )
        env = os.environ.copy()
        env["HOME"] = str(home)
        env["XDG_CACHE_HOME"] = str(home / ".cache")
        env["GIT_CONFIG_GLOBAL"] = os.devnull
        env["GIT_CONFIG_NOSYSTEM"] = "1"

        run([str(RUNNER), "install"], env=env)
        installed = home / ".vim" / "plugged" / "remote" / "plugin" / "test.vim"
        if not installed.is_file() or "= 1" not in installed.read_text(encoding="utf-8"):
            raise AssertionError("Plugin was not installed from the local remote")

        plugin.write_text("let g:dotfiles_vim_plug_test = 2\n", encoding="utf-8")
        run(["git", "add", "plugin/test.vim"], cwd=seed)
        run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
             "commit", "-m", "second"], cwd=seed)
        run(["git", "push", "origin", "HEAD:main"], cwd=seed)
        run([str(RUNNER), "update"], env=env)
        if "= 2" not in installed.read_text(encoding="utf-8"):
            raise AssertionError("Plugin was not updated from the local remote")

        run(["git", "remote", "set-url", "origin", str(temporary / "missing.git")],
            cwd=installed.parent.parent)
        failed = run([str(RUNNER), "update"], env=env, check=False)
        if failed.returncode == 0 or "update failed:" not in failed.stderr:
            raise AssertionError("Broken plugin remote was not reported")

        missing_home = temporary / "missing-home"
        (missing_home / ".vim" / "autoload").mkdir(parents=True)
        shutil.copy2(ROOT / "vim" / "autoload" / "plug.vim",
                     missing_home / ".vim" / "autoload" / "plug.vim")
        (missing_home / ".vimrc").write_text(
            "set nocompatible\ncall plug#begin('~/.vim/plugged')\n"
            "Plug 'file://{}'\ncall plug#end()\n".format(temporary / "missing.git"),
            encoding="utf-8",
        )
        missing_env = env.copy()
        missing_env["HOME"] = str(missing_home)
        missing_env["XDG_CACHE_HOME"] = str(missing_home / ".cache")
        failed = run([str(RUNNER), "install"], env=missing_env, check=False)
        if failed.returncode == 0 or "install failed:" not in failed.stderr:
            raise AssertionError("Broken plugin install was not reported")

    print("Vim plugin install, update, and failure checks passed")


if __name__ == "__main__":
    main()
