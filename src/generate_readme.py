import typing
from pathlib import Path


def generate_readme(url_mappings: typing.Dict[Path, str]) -> None:
    readme_content = \
'''
# Github local repository storage

Links
-----
'''

    for path, url in url_mappings.items():
        readme_content += '\n[{0}]({1})\n'.format((str(path)).split('/')[-1], url)

    return readme_content.strip()
