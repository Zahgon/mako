# mako/lexer.py
# Copyright 2006-2025 the Mako authors and contributors <see AUTHORS file>
#
# This module is part of Mako and is released under
# the MIT License: http://www.opensource.org/licenses/mit-license.php

"""provides the Lexer class for parsing template strings into parse trees."""

import codecs
import re

from mako import exceptions
from mako import parsetree
from mako.pygen import adjust_whitespace

_regexp_cache = {}


class Lexer:
    def __init__(
        self, text, filename=None, input_encoding=None, preprocessor=None
    ):
        self.text = text
        self.filename = filename
        self.template = parsetree.TemplateNode(self.filename)
        self.matched_lineno = 1
        self.matched_charpos = 0
        self.lineno = 1
        self.match_position = 0
        self.tag = []
        self.control_line = []
        self.ternary_stack = []
        self.encoding = input_encoding

        if preprocessor is None:
            self.preprocessor = []
        elif not hasattr(preprocessor, "__iter__"):
            self.preprocessor = [preprocessor]
        else:
            self.preprocessor = preprocessor

    @property
    def exception_kwargs(self):
        pass

    def match(self, regexp, flags=None):
        """compile the given regexp, cache the reg, and call match_reg()."""
        pass

    def match_reg(self, reg):
        """match the given regular expression object to the current text
        position.

        if a match occurs, update the current text and line position.

        """
        pass

    def parse_until_text(self, watch_nesting, *text):
        pass

    def append_node(self, nodecls, *args, **kwargs):
        pass

    _coding_re = re.compile(r"#.*coding[:=]\s*([-\w.]+).*\r?\n")

    def decode_raw_stream(self, text, decode_raw, known_encoding, filename):
        """given string/unicode or bytes/string, determine encoding
        from magic encoding comment, return body as unicode
        or raw if decode_raw=False

        """
        pass

    def parse(self):
        pass

    def match_tag_start(self):
        pass

    def match_tag_end(self):
        pass

    def match_end(self):
        pass

    def match_percent(self):
        pass

    def match_text(self):
        pass

    def match_python_block(self):
        pass

    def match_expression(self):
        pass

    def match_control_line(self):
        pass

    def match_comment(self):
        """matches the multiline version of a comment"""
        pass
