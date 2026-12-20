"""
Development Practices
=====================

Only the latest major release series is supported.

Documentation for each Pythonic FP project will be generated on GH-Pages
for the current and previous top level PyPI releases.

Project Dependencies
--------------------

The dependency graph on the :doc:`landing page <index>` shows what
each Pythonic FP project depends on at runtime: other Pythonic FP
projects, third party packages and Python standard library modules.
Typing used only by type checkers is left out. Typing with a runtime
effect, such as ``isinstance`` checks and abstract base classes, is
included.

Each project's ``pyproject.toml`` declares exactly the packages its
code imports, no more and no fewer, so no project relies on a
dependency arriving transitively.

The graph is drawn by hand from those dependencies and from each
project's imports, so update it whenever either changes.

Semantic Versioning and Rolling Releases
----------------------------------------

For the individual projects strict 3 digit semantic versioning has been
adopted, see `semantic versioning <https://semver.org>`_. Even though
the author does not like putting `caps on dependencies
<https://iscinumpy.dev/post/bound-version-constraints>`_ for library
modules, caps have been found to be necessary to prevent Pythonic FP API
changes from leaking back to prior releases.

To accomplish this, a series of rolling releases ``>=X.0.0,<X+1`` for
each Pythonic FP project will be used. The overall effort, pythonic-fp,
will also use the same three digit semantic versioning.

- **MAJOR** for incompatible API changes across the projects
- **MINOR** for backward compatible added functionality
- **PATCH** incremented for backward compatible bug fixes

All project libraries and the overall effort will share the same
``MAJOR`` release number to indicate a rolling release series.
Changes in ``MAJOR`` will provide opportunities for breaking API changes
based on lessons learned from library use. The current rolling release
started at ``6.0.0``.

This allows for more package management flexibility for software
developers using these libraries, and provides easier access
to the latest features.

Changelog
---------

Pythonic FP overarching
`CHANGELOG <https://github.com/grscheller/pythonic-fp/blob/main/CHANGELOG.md>`_.

Each individual Pythonic FP project has its own CHANGELOG too.

Test suites
-----------

Pytest based test suites are provided for unit and integration tests.
Each project has its own pytest based unit test suite. Integrated tests
are provided by the pythonic-fp project itself.

Any necessary dependency changes are made in pyproject.toml.

Unit test example
~~~~~~~~~~~~~~~~~

Test one project locally.

Clone the Pythonic FP fptools GitHub repo and its dependency repos in
the same parent directory.

  - grscheller/pythonic-fp-fptools
  - grscheller/pythonic-fp-booleans
  - grscheller/pythonic-fp-circulararray
  - grscheller/pythonic-fp-gadgets

Then,

.. code-block:: console

   $ cd pythonic-fp-fptools/
   $ uv lock --upgrade
   $ uv sync --group test
   $ uv run pytest

Integration tests
~~~~~~~~~~~~~~~~~

Clone the grscheller/pythonic-fp GitHub repo and all the Pythonic FP
projects all in the same parent directory.

.. code-block:: console

   $ cd pythonic-fp/
   $ uv lock --upgrade
   $ uv sync --group test
   $ uv run pytest

Building documentation
----------------------

Both the Pythonic FP homepage and documentation for each project are
automatically built with GitHub actions on pushing to GitHub.
Documentation for the latest release and previous release are on GitHub
Pages.

The Sphinx based documentation can also be built locally.

Build prerelease development docs locally
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Clone, say the ``grscheller/pythonic-fp-fptools`` repo.

.. code-block:: console

   $ cd pythonic-fp-fptools
   $ uv lock --upgrade
   $ uv sync --group docs
   $ cd docs/
   $ uv run make devel

Docs are built in the ``docs/devel`` directory. Development
documentation is not published on GH-Pages.

Build homepage locally
~~~~~~~~~~~~~~~~~~~~~~

Documentation builds use Sphinx from the docs dependency group. The
simplest way to build locally is using uv to manage your python
environments. Any environment with the docs group installed will
work; ``make`` will error out if sphinx-build is not on the PATH.

Clone ``grscheller/pythonic-fp``.

.. code-block:: console

   $ cd pythonic-fp
   $ uv lock --upgrade
   $ uv sync --group docs
   $ cd docs/
   $ uv run make homepage

The homepage is built in ``docs/build/``.

View homepage locally
~~~~~~~~~~~~~~~~~~~~~

To view either the Pythonic FP homepage.

  - from docs/ directory: ``$ python -m http.server 8080 -d build``
  - go to in browser: ``http://localhost:8080/``

Publishing on PyPI
------------------

Let's say we want to publish pythonic-fp-fptools on PyPI.

- Make sure you are on the main branch, all PyPI releases are
  pushed from there.
- Update pyproject.toml to the next release, say version `6.2.1`.
- Update docs/Makefile to the current `6.2.1` release and the
  previous `6.2.0` release.
- Update CHANGELOG.md
- Then from a shell (Fish used below)

.. code-block:: console

   $ uv lock --upgrade
   $ uv run --group test pytest
   $ rm -rf dist; and uv build; and uv publish dist/pythonic_fp_fptools-6.2.1*
   $ git commit  # usually commit message based on CHANGELOG.md
   $ git tag -s v6.2.1 -m 'pythonic-fp-fptools 6.2.1'; and git push --atomic --follow-tags origin main

"""
