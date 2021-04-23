#!env python3
import os
import sys
import atexit
from pathlib import Path

from github import Github
from colorama import Fore
from dotenv import dotenv_values

from src.pull import pull
from src.push import push
from src.cleanup import cleanup
from src.stopwatch import Stopwatch
from src.no_sep_print import nosep_print


os.chdir(sys.argv[1])
argv = sys.argv
argv.pop(1)

env_vars = dotenv_values((Path(__file__).parent.parent / '.env').resolve(strict=True))

watch = Stopwatch()

operation = 'Loading the github user and repo list'
watch.start(operation)
nosep_print(Fore.CYAN, operation)
github = Github(os.getenv('ACCESS_TOKEN'))
github_user = github.get_user()
repos = github_user.get_repos()
watch.finish()
print()


if '--cleanup' in argv:
    watch.start('Cleanup')
    nosep_print(Fore.CYAN, 'Cleaning up...')
    cleanup(repos, argv[1:])
    print()
    watch.finish()
    sys.exit(0)

def main():
    if 'pull' in argv:
        pull(argv[1:])
    elif 'push' in argv:
        push(github_user, repos, argv[1:])
    else:
        nosep_print(Fore.RED, 'Please pass an argument.')

main_watch = Stopwatch()

def print_end_message():
    nosep_print(Fore.BLUE, '\n-----------')
    main_watch.finish()
    nosep_print(Fore.BLUE, '-----------')

if __name__ == '__main__':
    main_watch.start('Main')
    nosep_print(Fore.CYAN, '-----------\nRunning main ...\n-----------\n')
    atexit.register(print_end_message)
    main()
