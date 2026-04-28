import contextlib
import pathlib
from pathlib import Path
import re
import time
from typing import Union
from unittest import mock


def flatten_result(result):
    pass


def result_lines(result):
    pass


def result_raw_lines(result):
    pass


def make_path(
    filespec: Union[Path, str],
    make_absolute: bool = True,
    check_exists: bool = False,
) -> Path:
    pass


def _unlink_path(path, missing_ok=False):
    # Replicate 3.8+ functionality in 3.7
    pass


def replace_file_with_dir(pathspec):
    pass


def file_with_template_code(filespec):
    pass


@contextlib.contextmanager
def rewind_compile_time(hours=1):
    pass
