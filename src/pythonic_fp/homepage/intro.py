"""
Pythonic FP is a collection of Python libraries to enable functional
programming paradigms in Python in a Pythonic way.

- These libraries work alongside

  - ordinary Python code
  - Python iterables
  - your type checkers

Install only the libraries you need. Each one brings along only the
Pythonic FP libraries it depends on.

Projects
--------

.. graphviz::
    :caption: Arrows point from each Pythonic FP project to its
              dependencies. Heavy arrows link Pythonic FP projects.
              Click any node for more information.

    digraph PythonicFP {
        bgcolor="#5a4d73";
        rankdir=LR; nodesep=0.25; ranksep=0.9;
        node [style=filled, fillcolor="#181616", fontcolor="#c8c093",
              color="#181616", target="_top"];
        edge [color="#c8c093", penwidth=1.5];

        booleans      [URL="https://grscheller.github.io/pythonic-fp-booleans/",      tooltip="pythonic-fp-booleans"];
        circulararray [URL="https://grscheller.github.io/pythonic-fp-circulararray/", tooltip="pythonic-fp-circulararray"];
        containers    [URL="https://grscheller.github.io/pythonic-fp-containers/",    tooltip="pythonic-fp-containers"];
        fptools       [URL="https://grscheller.github.io/pythonic-fp-fptools/",       tooltip="pythonic-fp-fptools"];
        gadgets       [URL="https://grscheller.github.io/pythonic-fp-gadgets/",       tooltip="pythonic-fp-gadgets"];
        iterables     [URL="https://grscheller.github.io/pythonic-fp-iterables/",     tooltip="pythonic-fp-iterables"];
        fp_numpy      [label="numpy", URL="https://grscheller.github.io/pythonic-fp-numpy/", tooltip="pythonic-fp-numpy"];
        queues        [URL="https://grscheller.github.io/pythonic-fp-queues/",        tooltip="pythonic-fp-queues"];
        splitends     [URL="https://grscheller.github.io/pythonic-fp-splitends/",     tooltip="pythonic-fp-splitends"];

        subgraph cluster_stdlib {
            label="Python standard library"; URL="https://docs.python.org/3/library/"; target="_top";
            style=dotted; penwidth=2.5; color="#dcd7ba"; fontcolor="#dcd7ba"; labelloc=b;
            node [shape=box, style="filled,dotted", color="#dcd7ba", penwidth=2, fillcolor="#5a4d73", fontcolor="#dcd7ba"];
            std_cabc      [label="collections.abc", URL="https://docs.python.org/3/library/collections.abc.html", tooltip="collections.abc"];
            std_abc       [label="abc",       URL="https://docs.python.org/3/library/abc.html",       tooltip="abc"];
            std_enum      [label="enum",      URL="https://docs.python.org/3/library/enum.html",      tooltip="enum"];
            std_re        [label="re",        URL="https://docs.python.org/3/library/re.html",        tooltip="re"];
            std_threading [label="threading", URL="https://docs.python.org/3/library/threading.html", tooltip="threading"];
            std_warnings  [label="warnings",  URL="https://docs.python.org/3/library/warnings.html",  tooltip="warnings"];
        }

        numpy_pkg [label="NumPy (third party)", shape=box,
                   style="filled,dashed", color="#dcd7ba",
                   penwidth=2, fillcolor="#5a4d73",
                   fontcolor="#dcd7ba", URL="https://numpy.org/",
                   tooltip="numpy"];

        containers    -> iterables     [color="#dcd7ba", penwidth=3];
        splitends     -> iterables     [color="#dcd7ba", penwidth=3];
        splitends     -> queues        [color="#dcd7ba", penwidth=3];
        splitends     -> gadgets       [color="#dcd7ba", penwidth=3];
        queues        -> fptools       [color="#dcd7ba", penwidth=3];
        queues        -> circulararray [color="#dcd7ba", penwidth=3];
        fptools       -> circulararray [color="#dcd7ba", penwidth=3];
        fptools       -> gadgets       [color="#dcd7ba", penwidth=3];
        fptools       -> booleans      [color="#dcd7ba", penwidth=3];
        circulararray -> gadgets       [color="#dcd7ba", penwidth=3];
        booleans      -> gadgets       [color="#dcd7ba", penwidth=3];
        iterables     -> gadgets       [color="#dcd7ba", penwidth=3];
        iterables     -> fptools       [color="#dcd7ba", penwidth=3];

        fp_numpy      -> numpy_pkg;
        fp_numpy      -> std_abc;
        fp_numpy      -> std_enum;
        fp_numpy      -> std_re;
        fp_numpy      -> std_warnings;
        iterables     -> std_enum;
        booleans      -> std_threading;
        gadgets       -> std_threading;
        circulararray -> std_cabc;
        containers    -> std_cabc;
        gadgets       -> std_cabc;
    }

Installation
------------

Pythonic FP requires Python 3.14 or later. Install each library you
need from PyPI, for example:

.. code-block:: console

    $ pip install pythonic-fp-fptools

Or, in a uv-managed project:

.. code-block:: console

    $ uv add pythonic-fp-fptools

.. note::

    Do not install the ``pythonic-fp`` package itself. It exists only
    to host this homepage and the integration tests.

Versioning
----------

The core Pythonic FP projects share a major version number, currently 6,
and work together within that major version. The containers, numpy and
splitends projects, which no other project depends on, have their own
major version numbers. Constrain each dependency to its current major
version, for example ``pythonic-fp-fptools>=6.2,<7``. See
:doc:`development` for the full versioning policy.

Goals
-----

- Support both stateful and functional programming styles
- Be efficient, extensible and fully embrace Python 3.14+ typing
- Threadsafe when practical, thread tolerant otherwise
- Be Pythonic

Non-Goals
---------

- Try to make Python a pure functional language
- Implement a functional domain specific language in Python

"""
