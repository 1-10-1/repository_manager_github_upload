import sys
import json
import string
import typing
from pathlib import Path

from colorama import Fore

from src.no_sep_print import nosep_print


repository_locations_json = Path(
    '/home/heart/Documents/repository_locations.json',
).resolve()

with open(repository_locations_json, 'r') as jsonf_io:
    paths = json.load(jsonf_io)['local_repository_paths']

def get_url_mappings(p: Path, pulling: bool = False) -> typing.Dict[Path, str]:

    mappings = {}
    unresolved_gitignores = []

    for path in paths:
        full_path = (Path('/home/heart/Documents/Programming/') / Path(path)).resolve()

        if not full_path.exists():
            nosep_print(
                Fore.RED,
                '{0!r} is not a valid path.'.format(str(full_path))
                + ' ({0!r}) {1!r}'.format(
                    str(repository_locations_json),
                    path
                )
            )
            sys.exit(1)

        if not pulling:
            if full_path == p:
                if not (full_path / '.gitignore').exists():
                    unresolved_gitignores.append(full_path / '.gitignore')
                    continue

        url = 'https://github.com/1-10-1/'
        url_path_string = str(full_path).split('/')[-1]

        for index, letter in enumerate(url_path_string):
            if index == 0:
                if letter == letter.upper():
                    url += letter.lower()
                    continue
                url += letter
            else:
                if letter.lower() not in string.ascii_lowercase:
                    url += '_'
                elif letter == letter.upper():
                    url += ('_' if not url[-1] == '_' else '') + letter.lower()
                else:
                    url += letter

        url += '_github_upload'

        mappings[full_path] = url

    if not len(unresolved_gitignores) == 0:
        nosep_print(
            Fore.RED,
            'Could not find the following gitignore files:\n{0}'.format(
                '\n'.join(
                    [
                        '{0!r}'.format(str(gitignore_location))
                        for gitignore_location in unresolved_gitignores
                    ]
                )
            ),
        )
        sys.exit(1)

    return mappings
