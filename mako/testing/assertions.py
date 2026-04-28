import contextlib
import re
import sys


def eq_(a, b, msg=None):
    """Assert a == b, with repr messaging on failure."""
    pass


def ne_(a, b, msg=None):
    """Assert a != b, with repr messaging on failure."""
    pass


def in_(a, b, msg=None):
    """Assert a in b, with repr messaging on failure."""
    pass


def not_in(a, b, msg=None):
    """Assert a in not b, with repr messaging on failure."""
    pass


def _assert_proper_exception_context(exception):
    """assert that any exception we're catching does not have a __context__
    without a __cause__, and that __suppress_context__ is never set.

    Python 3 will report nested as exceptions as "during the handling of
    error X, error Y occurred". That's not what we want to do. We want
    these exceptions in a cause chain.

    """
    pass


def _assert_proper_cause_cls(exception, cause_cls):
    """assert that any exception we're catching does not have a __context__
    without a __cause__, and that __suppress_context__ is never set.

    Python 3 will report nested as exceptions as "during the handling of
    error X, error Y occurred". That's not what we want to do. We want
    these exceptions in a cause chain.

    """
    pass


def assert_raises(except_cls, callable_, *args, **kw):
    pass


def assert_raises_with_proper_context(except_cls, callable_, *args, **kw):
    pass


def assert_raises_with_given_cause(
    except_cls, cause_cls, callable_, *args, **kw
):
    pass


def assert_raises_message(except_cls, msg, callable_, *args, **kwargs):
    pass


def assert_raises_message_with_proper_context(
    except_cls, msg, callable_, *args, **kwargs
):
    pass


def assert_raises_message_with_given_cause(
    except_cls, msg, cause_cls, callable_, *args, **kwargs
):
    pass


def _assert_raises(
    except_cls,
    callable_,
    args,
    kwargs,
    msg=None,
    check_context=False,
    cause_cls=None,
):
    pass


class _ErrorContainer:
    error = None


@contextlib.contextmanager
def _expect_raises(except_cls, msg=None, check_context=False, cause_cls=None):
    pass


def expect_raises(except_cls, check_context=False):
    pass


def expect_raises_message(except_cls, msg, check_context=False):
    pass


def expect_raises_with_proper_context(except_cls, check_context=True):
    pass


def expect_raises_message_with_proper_context(
    except_cls, msg, check_context=True
):
    pass
