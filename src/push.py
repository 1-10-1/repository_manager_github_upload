import os
import typing
from pathlib import Path
from datetime import datetime
from shutil import move, rmtree

from colorama import Fore
from github import AuthenticatedUser
from github.Repository import Repository

from src.stopwatch import Stopwatch
from src.no_sep_print import nosep_print
from src.generate_readme import generate_readme
from src.fp_url_mappings import repository_locations_json, get_url_mappings


def create_repo(repo_url: str, s_repo_path: str, github_user: AuthenticatedUser):
    operation = 'Creating a repo at {0!r} for {1!r}'.format(
        repo_url, s_repo_path,
    )
    nosep_print(Fore.CYAN, operation)
    watch.start(operation)
    github_user.create_repo(name=repo_url.split('/')[-1], private=True)
    nosep_print(
        Fore.BLUE, 'Successfully created a repo at {0!r} for {1!r}.\n'.format(
            repo_url, s_repo_path
        ),
    )
    watch.finish()

watch = Stopwatch()

def push(
    github_user: AuthenticatedUser,
    repos: typing.List[Repository],
    argv: typing.List[typing.Any],
):
    try:
        repo_path = Path(argv[1]).resolve(strict=True)
        s_repo_path = str(repo_path)
        if not repo_path.is_dir():
            nosep_print(Fore.RED, '{0!r} is not a dir.'.format(s_repo_path))
            return
    except IndexError:
        nosep_print(Fore.RED, 'Please pass a repository path.')
        return
    except FileNotFoundError:
        nosep_print(Fore.RED, 'Could not find directory {0!r}.'.format(argv[1]))
        return

    mappings = get_url_mappings(repo_path)

    readme = Path('/home/heart/Documents/README.md')
    if repo_path == readme.parent:
        readme.touch(exist_ok=True)
        with open(readme, 'w') as readmeio:
            readmeio.write(generate_readme(mappings))

    if repo_path not in mappings:
        nosep_print(Fore.RED, '{0!r} is not inside {1!r}.'.format(
            s_repo_path, str(repository_locations_json),
        ))
        return

    repo_url = mappings[repo_path]
    git_folder_path = repo_path / '.git'
    actual_git_folder_path = repo_path / '.actual_git'

    if git_folder_path.exists():
        operation = 'Moving {0!r} to {1!r}'.format(
            str(git_folder_path),
            str(actual_git_folder_path),
        )
        nosep_print(
            Fore.CYAN,
            operation,
        )
        watch.start(operation)
        move(git_folder_path, str(actual_git_folder_path))
        watch.finish()
        print()

    if repo_url not in [repo.html_url for repo in repos]:
        create_repo(repo_url, s_repo_path, github_user)
    else:
        operation = 'Re-creating the repo at {0!r}'.format(repo_url)
        print(Fore.CYAN, operation)
        watch.start(operation)
        github_user.get_repo(repo_url.split('/')[-1]).delete()
        create_repo(repo_url, s_repo_path, github_user)
        watch.finish()

    operation = 'Uploading the local repo at {0!r} to {1!r}'.format(
        s_repo_path, repo_url
    )
    nosep_print(
        Fore.CYAN,
        operation,
        '\n',
        Fore.GREEN,
    )

    watch.start(operation)
    os.system(
        'cd {0}\n'.format(str(s_repo_path))
        + 'git init\n'
        + 'git add .\n'
        + 'git commit -m {0!r}\n'.format(
            datetime.now().strftime(
                '%a_%b_%d_%Y_%I:%M:%S_%p'
            )
        )
        + 'git remote add origin {0!r}\n'.format(
            repo_url
        )
        + 'git push origin master'
    )
    watch.finish()
    print()

    operation = 'Removing {0!r}'.format(str(git_folder_path))
    nosep_print(Fore.CYAN, '\n', operation)
    watch.start(operation)
    rmtree(git_folder_path)
    watch.finish()
    print()

    if '--remove-local' in argv or '-rl' in argv:
        if input(
            '\n'
            + Fore.YELLOW
            + 'Are you sure you want to empty {0!r}?\n> '.format(
            s_repo_path
        )).lower() != 'y':
            nosep_print(Fore.YELLOW, 'Exitting. The input was not "y".')
            return

        operation = 'Clearing {0!r}'.format(s_repo_path)
        nosep_print(Fore.CYAN, operation)
        watch.start(operation)
        rmtree(repo_path)
        repo_path.mkdir()
        watch.finish()
        return

    if actual_git_folder_path.exists():
        operation = 'Moving {1!r} to {0!r}'.format(
            str(git_folder_path),
            str(actual_git_folder_path),
        )
        nosep_print(Fore.CYAN, operation)
        watch.start(operation)
        move(actual_git_folder_path, git_folder_path)
        watch.finish()
        print()
