# mako/codegen.py
# Copyright 2006-2025 the Mako authors and contributors <see AUTHORS file>
#
# This module is part of Mako and is released under
# the MIT License: http://www.opensource.org/licenses/mit-license.php

"""provides functionality for rendering a parsetree constructing into module
source code."""

import json
import re
import time

from mako import ast
from mako import exceptions
from mako import filters
from mako import parsetree
from mako import util
from mako.pygen import PythonPrinter

MAGIC_NUMBER = 10

# names which are hardwired into the
# template and are not accessed via the
# context itself
TOPLEVEL_DECLARED = {"UNDEFINED", "STOP_RENDERING"}
RESERVED_NAMES = {"context", "loop"}.union(TOPLEVEL_DECLARED)


def compile(  # noqa
    node,
    uri,
    filename=None,
    default_filters=None,
    buffer_filters=None,
    imports=None,
    future_imports=None,
    source_encoding=None,
    generate_magic_comment=True,
    strict_undefined=False,
    enable_loop=True,
    reserved_names=frozenset(),
):
    """Generate module source code given a parsetree node,
    uri, and optional source filename"""
    pass


class _CompileContext:
    def __init__(
        self,
        uri,
        filename,
        default_filters,
        buffer_filters,
        imports,
        future_imports,
        source_encoding,
        generate_magic_comment,
        strict_undefined,
        enable_loop,
        reserved_names,
    ):
        self.uri = uri
        self.filename = filename
        self.default_filters = default_filters
        self.buffer_filters = buffer_filters
        self.imports = imports
        self.future_imports = future_imports
        self.source_encoding = source_encoding
        self.generate_magic_comment = generate_magic_comment
        self.strict_undefined = strict_undefined
        self.enable_loop = enable_loop
        self.reserved_names = reserved_names


class _GenerateRenderMethod:
    """A template visitor object which generates the
    full module source for a template.

    """

    def __init__(self, printer, compiler, node):
        self.printer = printer
        self.compiler = compiler
        self.node = node
        self.identifier_stack = [None]
        self.in_def = isinstance(node, (parsetree.DefTag, parsetree.BlockTag))

        if self.in_def:
            name = "render_%s" % node.funcname
            args = node.get_argument_expressions()
            filtered = len(node.filter_args.args) > 0
            buffered = eval(node.attributes.get("buffered", "False"))
            cached = eval(node.attributes.get("cached", "False"))
            defs = None
            pagetag = None
            if node.is_block and not node.is_anonymous:
                args += ["**pageargs"]
        else:
            defs = self.write_toplevel()
            pagetag = self.compiler.pagetag
            name = "render_body"
            if pagetag is not None:
                args = pagetag.body_decl.get_argument_expressions()
                if not pagetag.body_decl.kwargs:
                    args += ["**pageargs"]
                cached = eval(pagetag.attributes.get("cached", "False"))
                self.compiler.enable_loop = self.compiler.enable_loop or eval(
                    pagetag.attributes.get("enable_loop", "False")
                )
            else:
                args = ["**pageargs"]
                cached = False
            buffered = filtered = False
        if args is None:
            args = ["context"]
        else:
            args = [a for a in ["context"] + args]

        self.write_render_callable(
            pagetag or node, name, args, buffered, filtered, cached
        )

        if defs is not None:
            for node in defs:
                _GenerateRenderMethod(printer, compiler, node)

        if not self.in_def:
            self.write_metadata_struct()

    def write_metadata_struct(self):
        pass

    @property
    def identifiers(self):
        pass

    def write_toplevel(self):
        """Traverse a template structure for module-level directives and
        generate the start of module-level code.

        """
        pass

    def write_render_callable(
        self, node, name, args, buffered, filtered, cached
    ):
        """write a top-level render callable.

        this could be the main render() method or that of a top-level def."""
        pass

    def write_module_code(self, module_code):
        """write module-level template code, i.e. that which
        is enclosed in <%! %> tags in the template."""
        pass

    def write_inherit(self, node):
        """write the module-level inheritance-determination callable."""
        pass

    def write_namespaces(self, namespaces):
        """write the module-level namespace-generating callable."""
        pass

    def write_variable_declares(self, identifiers, toplevel=False, limit=None):
        """write variable declarations at the top of a function.

        the variable declarations are in the form of callable
        definitions for defs and/or name lookup within the
        function's context argument. the names declared are based
        on the names that are referenced in the function body,
        which don't otherwise have any explicit assignment
        operation. names that are assigned within the body are
        assumed to be locally-scoped variables and are not
        separately declared.

        for def callable definitions, if the def is a top-level
        callable then a 'stub' callable is generated which wraps
        the current Context into a closure. if the def is not
        top-level, it is fully rendered as a local closure.

        """
        pass

    def write_def_decl(self, node, identifiers):
        """write a locally-available callable referencing a top-level def"""
        pass

    def write_inline_def(self, node, identifiers, nested):
        """write a locally-available def callable inside an enclosing def."""
        pass

    def write_def_finish(
        self, node, buffered, filtered, cached, callstack=True
    ):
        """write the end section of a rendering function, either outermost or
        inline.

        this takes into account if the rendering function was filtered,
        buffered, etc.  and closes the corresponding try: block if any, and
        writes code to retrieve captured content, apply filters, send proper
        return value."""
        pass

    def write_cache_decorator(
        self,
        node_or_pagetag,
        name,
        args,
        buffered,
        identifiers,
        inline=False,
        toplevel=False,
    ):
        """write a post-function decorator to replace a rendering
        callable with a cached version of itself."""
        pass

    def create_filter_callable(self, args, target, is_expression):
        """write a filter-applying expression based on the filters
        present in the given filter names, adjusting for the global
        'default' filter aliases as needed."""
        pass

    def visitExpression(self, node):
        pass

    def visitControlLine(self, node):
        pass

    def visitText(self, node):
        pass

    def visitTextTag(self, node):
        pass

    def visitCode(self, node):
        pass

    def visitIncludeTag(self, node):
        pass

    def visitNamespaceTag(self, node):
        pass

    def visitDefTag(self, node):
        pass

    def visitBlockTag(self, node):
        pass

    def visitCallNamespaceTag(self, node):
        # TODO: we can put namespace-specific checks here, such
        # as ensure the given namespace will be imported,
        # pre-import the namespace, etc.
        pass

    def visitCallTag(self, node):
        pass


class _Identifiers:
    """tracks the status of identifier names as template code is rendered."""

    def __init__(self, compiler, node=None, parent=None, nested=False):
        if parent is not None:
            # if we are the branch created in write_namespaces(),
            # we don't share any context from the main body().
            if isinstance(node, parsetree.NamespaceTag):
                self.declared = set()
                self.topleveldefs = util.SetLikeDict()
            else:
                # things that have already been declared
                # in an enclosing namespace (i.e. names we can just use)
                self.declared = (
                    set(parent.declared)
                    .union([c.name for c in parent.closuredefs.values()])
                    .union(parent.locally_declared)
                    .union(parent.argument_declared)
                )

                # if these identifiers correspond to a "nested"
                # scope, it means whatever the parent identifiers
                # had as undeclared will have been declared by that parent,
                # and therefore we have them in our scope.
                if nested:
                    self.declared = self.declared.union(parent.undeclared)

                # top level defs that are available
                self.topleveldefs = util.SetLikeDict(**parent.topleveldefs)
        else:
            self.declared = set()
            self.topleveldefs = util.SetLikeDict()

        self.compiler = compiler

        # things within this level that are referenced before they
        # are declared (e.g. assigned to)
        self.undeclared = set()

        # things that are declared locally.  some of these things
        # could be in the "undeclared" list as well if they are
        # referenced before declared
        self.locally_declared = set()

        # assignments made in explicit python blocks.
        # these will be propagated to
        # the context of local def calls.
        self.locally_assigned = set()

        # things that are declared in the argument
        # signature of the def callable
        self.argument_declared = set()

        # closure defs that are defined in this level
        self.closuredefs = util.SetLikeDict()

        self.node = node

        if node is not None:
            node.accept_visitor(self)

        illegal_names = self.compiler.reserved_names.intersection(
            self.locally_declared
        )
        if illegal_names:
            raise exceptions.NameConflictError(
                "Reserved words declared in template: %s"
                % ", ".join(illegal_names)
            )

    def branch(self, node, **kwargs):
        """create a new Identifiers for a new Node, with
        this Identifiers as the parent."""
        pass

    @property
    def defs(self):
        pass

    def __repr__(self):
        return (
            "Identifiers(declared=%r, locally_declared=%r, "
            "undeclared=%r, topleveldefs=%r, closuredefs=%r, "
            "argumentdeclared=%r)"
            % (
                list(self.declared),
                list(self.locally_declared),
                list(self.undeclared),
                [c.name for c in self.topleveldefs.values()],
                [c.name for c in self.closuredefs.values()],
                self.argument_declared,
            )
        )

    def check_declared(self, node):
        """update the state of this Identifiers with the undeclared
        and declared identifiers of the given node."""
        pass

    def add_declared(self, ident):
        pass

    def visitExpression(self, node):
        pass

    def visitControlLine(self, node):
        pass

    def visitCode(self, node):
        pass

    def visitNamespaceTag(self, node):
        # only traverse into the sub-elements of a
        # <%namespace> tag if we are the branch created in
        # write_namespaces()
        pass

    def _check_name_exists(self, collection, node):
        pass

    def visitDefTag(self, node):
        pass

    def visitBlockTag(self, node):
        pass

    def visitTextTag(self, node):
        pass

    def visitIncludeTag(self, node):
        pass

    def visitPageTag(self, node):
        pass

    def visitCallNamespaceTag(self, node):
        pass

    def visitCallTag(self, node):
        pass


_FOR_LOOP = re.compile(
    r"^for\s+((?:\(?)\s*"
    r"(?:\(?)\s*[A-Za-z_][A-Za-z_0-9]*"
    r"(?:\s*,\s*(?:[A-Za-z_][A-Za-z_0-9]*),??)*\s*(?:\)?)"
    r"(?:\s*,\s*(?:"
    r"(?:\(?)\s*[A-Za-z_][A-Za-z_0-9]*"
    r"(?:\s*,\s*(?:[A-Za-z_][A-Za-z_0-9]*),??)*\s*(?:\)?)"
    r"),??)*\s*(?:\)?))\s+in\s+(.*):"
)


def mangle_mako_loop(node, printer):
    """converts a for loop into a context manager wrapped around a for loop
    when access to the `loop` variable has been detected in the for loop body
    """
    pass


class LoopVariable:
    """A node visitor which looks for the name 'loop' within undeclared
    identifiers."""

    def __init__(self):
        self.detected = False

    def _loop_reference_detected(self, node):
        pass

    def visitControlLine(self, node):
        pass

    def visitCode(self, node):
        pass

    def visitExpression(self, node):
        pass
