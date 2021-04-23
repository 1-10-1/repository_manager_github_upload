import os
import sys
import typing
from pathlib import Path
from shutil import rmtree, move

from colorama import Fore

from src.stopwatch import Stopwatch
from src.no_sep_print import nosep_print
from src.fp_url_mappings import repository_locations_json, get_url_mappings


watch = Stopwatch()

def pull(
    argv: typing.List[typing.Any],
):
    try:
        repo_path = Path(argv[1]).resolve(strict=True)
        s_repo_path = str(repo_path)
        if not repo_path.is_dir():
            nosep_print(Fore.RED, '{0!r} is not a dir.'.format(s_repo_path))
            return

        if len(list(repo_path.glob('*'))) != 0:
            nosep_print(Fore.RED, '{0!r} is not empty.'.format(s_repo_path))
            return
    except IndexError:
        nosep_print(Fore.RED, 'Please pass a repository path.')
        return
    except FileNotFoundError:
        nosep_print(Fore.RED, 'Could not find directory {0!r}.'.format(argv[1]))
        return

    mappings = get_url_mappings(repo_path, pulling=True)

    if repo_path not in mappings:
        nosep_print(Fore.RED, '{0!r} is not inside {1!r}.'.format(
            s_repo_path, str(repository_locations_json),
        ))
        sys.exit(1)

    os.chdir(repo_path)

    repo_url = mappings[repo_path]

    operation = 'Downloading the repo at {0!r} to {1!r}'.format(
        repo_url, s_repo_path
    )
    nosep_print(
        Fore.CYAN,
        operation,
        '\n',
        Fore.GREEN,
    )
    watch.start(operation)
    os.system(
        'git init\n'
        + 'git remote add origin {0!r}.git\n'.format(
            repo_url
        )
        + 'git pull origin master'
    )
    nosep_print('\n', Fore.BLUE, 'Successfully downloaded {0!r} to {1!r}'.format(
        repo_url, s_repo_path,
    ))
    watch.finish()
    print()

    git_path = repo_path / '.git'
    agit_path = repo_path / '.actual_git'

    operation = 'Deleting {0!r} and moving {1!r} to {0!r}'.format(
        str(git_path),
        str(agit_path),
    )
    nosep_print(Fore.CYAN, operation)
    watch.start(operation)
    rmtree(git_path)
    try:
        move(agit_path, git_path)
    except FileNotFoundError:
        pass
    watch.finish()
