"""Alternative à tox : l'automatisation s'écrit en Python."""

import nox

nox.options.sessions = ["quality", "tests"]


@nox.session
def quality(session: nox.Session) -> None:
    session.install(".[dev]")
    session.run("ruff", "check", "bibliotheque", "tests")
    session.run("ruff", "format", "--check", "bibliotheque", "tests")
    session.run("mypy")
    session.run("bandit", "-c", "pyproject.toml", "-r", "bibliotheque", "-q")


@nox.session(python=["3.10", "3.11", "3.12", "3.13"])
def tests(session: nox.Session) -> None:
    session.install(".[dev]")
    session.run(
        "pytest",
        "--cov=bibliotheque",
        "--cov-branch",
        "--cov-fail-under=80",
    )