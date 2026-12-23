"""
Development Practices
=====================

Only the latest major release of each project is supported.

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

Each Pythonic FP project uses strict 3 digit semantic versioning, see
`semantic versioning <https://semver.org>`_.

- **MAJOR** for incompatible API changes
- **MINOR** for backward compatible added functionality
- **PATCH** for backward compatible bug fixes

Core and leaf projects
~~~~~~~~~~~~~~~~~~~~~~

A **leaf** project is one that no other Pythonic FP project depends on
at runtime. In the dependency graph on the :doc:`landing page <index>`,
no arrows point to it. All other projects are **core** projects.

The current leaf projects are

- pythonic-fp-containers
- pythonic-fp-numpy
- pythonic-fp-splitends

Core projects share the same ``MAJOR`` number, which identifies a
rolling release series. Within a series they are released independently
and are expected to work together. Breaking API changes to core projects
wait for the next series. The current series started at ``6.0.0``.

A leaf project may increase its ``MAJOR`` number at any time, since
doing so cannot break another project. Its ``MAJOR`` number need not
match that of the core projects. The dependencies declared in its
``pyproject.toml`` determine which core series it works with.

If a project starts depending on a leaf project, the leaf becomes a core
project. It keeps its version number until the next rolling release
series starts. The ``MAJOR`` number for the new series must be larger
than that of every core project.

Dependency caps
~~~~~~~~~~~~~~~

Every dependency on another Pythonic FP project is capped at the next
``MAJOR`` number of that dependency, for example ``>=6.2,<7``. This
applies to core and leaf projects alike.

The author does not like putting `caps on dependencies
<https://iscinumpy.dev/post/bound-version-constraints>`_ for library
modules, but has found them necessary. A cap added after a dependency
breaks its API does not protect releases already on PyPI. Package
managers can still select an older, uncapped release and pair it with
the incompatible dependency.

The pythonic-fp project
~~~~~~~~~~~~~~~~~~~~~~~

The version number of pythonic-fp itself has a different meaning.

- **MAJOR** a new rolling release series starts
- **MINOR** homepage or policy changes, additional integration tests
- **PATCH** typos and minor wording changes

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
- For a new ``MAJOR`` release of a leaf project, also update its bounds
  in the test dependency group of the pythonic-fp ``pyproject.toml``.
- Then from a shell (Fish used below)

.. code-block:: console

   $ uv lock --upgrade
   $ uv run --group test pytest
   $ rm -rf dist; and uv build; and uv publish dist/pythonic_fp_fptools-6.2.1*
   $ git commit  # usually commit message based on CHANGELOG.md
   $ git tag -s v6.2.1 -m 'pythonic-fp-fptools 6.2.1'; and git push --atomic --follow-tags origin main

"""
