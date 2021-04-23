import typing
import shutil
from pathlib import Path

from colorama import Fore
from github.Repository import Repository

from src.stopwatch import Stopwatch
from src.no_sep_print import nosep_print
from src.fp_url_mappings import repository_locations_json, get_url_mappings


watch = Stopwatch()

def cleanup(
    repos: typing.List[Repository],
    argv: typing.List[typing.Any],
):
    mappings = get_url_mappings(dont_search_gitignore=True)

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
        nosep_print(Fore.RED, 'Could not find directory {0!r}'.format(argv[1]))
        return

    if repo_path not in mappings:
        nosep_print(Fore.RED, '{0!r} is not inside {1!r}.'.format(
            s_repo_path, str(repository_locations_json),
        ))
        return

    repo_urls = [repo.html_url for repo in repos]
    print()
    for path, url in mappings.items():
        if path == repo_path:
            repo_url = url
    if (repo_path / '.git').exists():
        gitspath = str(repo_path / '.git')
        watch.start('Deleting the .git file at {0!r}'.format(gitspath))
        nosep_print(Fore.CYAN, 'Deleting {0!r}...'.format(gitspath))
        shutil.rmtree(repo_path / '.git')
        nosep_print(Fore.BLUE, 'Successfully deleted {0!r}.'.format(
                gitspath
            ),
        )
        watch.finish()
    else:
        nosep_print(
            Fore.YELLOW,
            '.git was not found at {0!r}. Was it manually removed?'.format(
                s_repo_path,
            )
        )
    nosep_print(Fore.BLACK, '----------')
    if repo_url not in repo_urls:
        nosep_print(
            Fore.YELLOW,
            'The repository that is supposed to be at'
            + ' {0!r} is not there. Was it manually removed?'.format(
                repo_url
            )
        )
    else:
        for repo in repos:
            if repo_url == repo.html_url:
                watch.start('Deleting the repo at {0!r}'.format(repo_url))
                nosep_print(Fore.CYAN, 'Deleting {0!r}...'.format(repo_url))
                repo.delete()
                nosep_print(Fore.BLUE, 'Successfully deleted {0!r}.'.format(repo_url))
                watch.finish()
