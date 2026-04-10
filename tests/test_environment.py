"""Collection of tests around loading extensions."""

import pytest

from cookiecutter.environment import StrictEnvironment
from cookiecutter.exceptions import TemplateExtensionPermissionDenied, UnknownExtension


def test_env_should_raise_for_unknown_extension() -> None:
    """Test should raise if extension not installed in system."""
    context = {'cookiecutter': {'_extensions': ['foobar']}}

    with pytest.raises(UnknownExtension) as err:
        StrictEnvironment(context=context, keep_trailing_newline=True)

    assert 'Unable to load extension: ' in str(err.value)


def test_env_should_come_with_default_extensions() -> None:
    """Verify default extensions loaded with StrictEnvironment."""
    env = StrictEnvironment(keep_trailing_newline=True)
    assert 'cookiecutter.extensions.JsonifyExtension' in env.extensions
    assert 'cookiecutter.extensions.RandomStringExtension' in env.extensions
    assert 'cookiecutter.extensions.SlugifyExtension' in env.extensions
    assert 'cookiecutter.extensions.TimeExtension' in env.extensions
    assert 'cookiecutter.extensions.UUIDExtension' in env.extensions


def test_env_should_reject_template_extensions_when_disabled() -> None:
    """Verify template-defined extensions respect the hook consent boundary."""
    context = {'cookiecutter': {'_extensions': ['foobar']}}

    with pytest.raises(TemplateExtensionPermissionDenied) as err:
        StrictEnvironment(
            context=context,
            keep_trailing_newline=True,
            allow_template_extensions=False,
        )

    assert 'Template-defined extensions are disabled' in str(err.value)


def test_env_should_keep_default_extensions_when_template_extensions_disabled() -> None:
    """Verify built-in extensions still load when custom ones are blocked."""
    env = StrictEnvironment(
        context={'cookiecutter': {}},
        keep_trailing_newline=True,
        allow_template_extensions=False,
    )

    assert 'cookiecutter.extensions.TimeExtension' in env.extensions
