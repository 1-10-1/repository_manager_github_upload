#!env python3
import os
from pathlib import Path
import sys

os.system(
    'cd {0!r}'.format(str(Path(__file__).parent.resolve()))
    + ' && pipenv run start {0} {1}'.format(os.getcwd(), ' '.join(sys.argv[1:]))
)
