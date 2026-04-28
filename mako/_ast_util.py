# mako/_ast_util.py
# Copyright 2006-2025 the Mako authors and contributors <see AUTHORS file>
#
# This module is part of Mako and is released under
# the MIT License: http://www.opensource.org/licenses/mit-license.php

"""
ast
~~~

This is a stripped down version of Armin Ronacher's ast module.

:copyright: Copyright 2008 by Armin Ronacher.
:license: Python License.
"""

from _ast import Add
from _ast import And
from _ast import AST
from _ast import BitAnd
from _ast import BitOr
from _ast import BitXor
from _ast import Div
from _ast import Eq
from _ast import FloorDiv
from _ast import Gt
from _ast import GtE
from _ast import If
from _ast import In
from _ast import Invert
from _ast import Is
from _ast import IsNot
from _ast import LShift
from _ast import Lt
from _ast import LtE
from _ast import Mod
from _ast import Mult
from _ast import Name
from _ast import Not
from _ast import NotEq
from _ast import NotIn
from _ast import Or
from _ast import PyCF_ONLY_AST
from _ast import RShift
from _ast import Sub
from _ast import UAdd
from _ast import USub

BOOLOP_SYMBOLS = {And: "and", Or: "or"}

BINOP_SYMBOLS = {
    Add: "+",
    Sub: "-",
    Mult: "*",
    Div: "/",
    FloorDiv: "//",
    Mod: "%",
    LShift: "<<",
    RShift: ">>",
    BitOr: "|",
    BitAnd: "&",
    BitXor: "^",
}

CMPOP_SYMBOLS = {
    Eq: "==",
    Gt: ">",
    GtE: ">=",
    In: "in",
    Is: "is",
    IsNot: "is not",
    Lt: "<",
    LtE: "<=",
    NotEq: "!=",
    NotIn: "not in",
}

UNARYOP_SYMBOLS = {Invert: "~", Not: "not", UAdd: "+", USub: "-"}

ALL_SYMBOLS = {}
ALL_SYMBOLS.update(BOOLOP_SYMBOLS)
ALL_SYMBOLS.update(BINOP_SYMBOLS)
ALL_SYMBOLS.update(CMPOP_SYMBOLS)
ALL_SYMBOLS.update(UNARYOP_SYMBOLS)


def parse(expr, filename="<unknown>", mode="exec"):
    """Parse an expression into an AST node."""
    pass


def iter_fields(node):
    """Iterate over all fields of a node, only yielding existing fields."""
    pass


class NodeVisitor:
    """
    Walks the abstract syntax tree and call visitor functions for every node
    found.  The visitor functions may return values which will be forwarded
    by the `visit` method.

    Per default the visitor functions for the nodes are ``'visit_'`` +
    class name of the node.  So a `TryFinally` node visit function would
    be `visit_TryFinally`.  This behavior can be changed by overriding
    the `get_visitor` function.  If no visitor function exists for a node
    (return value `None`) the `generic_visit` visitor is used instead.

    Don't use the `NodeVisitor` if you want to apply changes to nodes during
    traversing.  For this a special visitor exists (`NodeTransformer`) that
    allows modifications.
    """

    def get_visitor(self, node):
        """
        Return the visitor function for this node or `None` if no visitor
        exists for this node.  In that case the generic visit function is
        used instead.
        """
        pass

    def visit(self, node):
        """Visit a node."""
        pass

    def generic_visit(self, node):
        """Called if no explicit visitor function exists for a node."""
        pass


class NodeTransformer(NodeVisitor):
    """
    Walks the abstract syntax tree and allows modifications of nodes.

    The `NodeTransformer` will walk the AST and use the return value of the
    visitor functions to replace or remove the old node.  If the return
    value of the visitor function is `None` the node will be removed
    from the previous location otherwise it's replaced with the return
    value.  The return value may be the original node in which case no
    replacement takes place.

    Here an example transformer that rewrites all `foo` to `data['foo']`::

        class RewriteName(NodeTransformer):

            def visit_Name(self, node):
                return copy_location(Subscript(
                    value=Name(id='data', ctx=Load()),
                    slice=Index(value=Str(s=node.id)),
                    ctx=node.ctx
                ), node)

    Keep in mind that if the node you're operating on has child nodes
    you must either transform the child nodes yourself or call the generic
    visit function for the node first.

    Nodes that were part of a collection of statements (that applies to
    all statement nodes) may also return a list of nodes rather than just
    a single node.

    Usually you use the transformer like this::

        node = YourTransformer().visit(node)
    """

    def generic_visit(self, node):
        pass


class SourceGenerator(NodeVisitor):
    """
    This visitor is able to transform a well formed syntax tree into python
    sourcecode.  For more details have a look at the docstring of the
    `node_to_source` function.
    """

    def __init__(self, indent_with):
        self.result = []
        self.indent_with = indent_with
        self.indentation = 0
        self.new_lines = 0

    def write(self, x):
        pass

    def newline(self, n=1):
        pass

    def body(self, statements):
        pass

    def body_or_else(self, node):
        pass

    def signature(self, node):
        pass

    def decorators(self, node):
        pass

    # Statements

    def visit_Assign(self, node):
        pass

    def visit_AugAssign(self, node):
        pass

    def visit_ImportFrom(self, node):
        pass

    def visit_Import(self, node):
        pass

    def visit_Expr(self, node):
        pass

    def visit_FunctionDef(self, node):
        pass

    def visit_ClassDef(self, node):
        pass

    def visit_If(self, node):
        pass

    def visit_For(self, node):
        pass

    def visit_While(self, node):
        pass

    def visit_With(self, node):
        pass

    def visit_Pass(self, node):
        pass

    def visit_Print(self, node):
        # XXX: python 2.6 only
        pass

    def visit_Delete(self, node):
        pass

    def visit_TryExcept(self, node):
        pass

    def visit_TryFinally(self, node):
        pass

    def visit_Global(self, node):
        pass

    def visit_Nonlocal(self, node):
        pass

    def visit_Return(self, node):
        pass

    def visit_Break(self, node):
        pass

    def visit_Continue(self, node):
        pass

    def visit_Raise(self, node):
        # XXX: Python 2.6 / 3.0 compatibility
        pass

    # Expressions

    def visit_Attribute(self, node):
        pass

    def visit_Call(self, node):
        pass

    def visit_Name(self, node):
        pass

    def visit_NameConstant(self, node):
        pass

    def visit_arg(self, node):
        pass

    def visit_Str(self, node):
        pass

    def visit_Bytes(self, node):
        pass

    def visit_Num(self, node):
        pass

    # newly needed in Python 3.8
    def visit_Constant(self, node):
        pass

    def visit_Tuple(self, node):
        pass

    def sequence_visit(left, right):
        def visit(self, node):
            pass

        return visit

    visit_List = sequence_visit("[", "]")
    visit_Set = sequence_visit("{", "}")
    del sequence_visit

    def visit_Dict(self, node):
        pass

    def visit_BinOp(self, node):
        pass

    def visit_BoolOp(self, node):
        pass

    def visit_Compare(self, node):
        pass

    def visit_UnaryOp(self, node):
        pass

    def visit_Subscript(self, node):
        pass

    def visit_Slice(self, node):
        pass

    def visit_ExtSlice(self, node):
        pass

    def visit_Yield(self, node):
        pass

    def visit_Lambda(self, node):
        pass

    def visit_Ellipsis(self, node):
        pass

    def generator_visit(left, right):
        def visit(self, node):
            pass

        return visit

    visit_ListComp = generator_visit("[", "]")
    visit_GeneratorExp = generator_visit("(", ")")
    visit_SetComp = generator_visit("{", "}")
    del generator_visit

    def visit_DictComp(self, node):
        pass

    def visit_IfExp(self, node):
        pass

    def visit_Starred(self, node):
        pass

    def visit_Repr(self, node):
        # XXX: python 2.6 only
        pass

    # Helper Nodes

    def visit_alias(self, node):
        pass

    def visit_comprehension(self, node):
        pass

    def visit_excepthandler(self, node):
        pass
