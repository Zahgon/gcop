import os
import subprocess
from enum import Enum
from functools import wraps
from pathlib import Path
from typing import Callable, Dict, List, Literal, Optional

import click
import pne
import questionary
import requests
import typer
from dotenv import load_dotenv
from pydantic import BaseModel, Field

from gcop import prompt, version
from gcop.config import GcopConfig, ModelConfig, get_config
from gcop.utils import check_version_update, migrate_config_if_needed
from gcop.utils.logger import Color, logger

load_dotenv()

app = typer.Typer(
    name="gcop",
    help="gcop is your local git command copilot",
    add_completion=False,
)


class CommitMessage(BaseModel):
    thought: str = Field(
        ..., description="the reasoning of why output these commit messages"
    )  # noqa
    content: str = Field(
        ...,
        description="git commit messages based on guidelines",  # noqa
    )


def get_git_diff(diff_type: Literal["--staged", "--cached"]) -> str:
    """Get git diff

    Args:
        diff_type(str): diff type, --staged or --cached

    Returns:
        str: git diff
    """
    pass


def generate_commit_message(
    diff: str,
    instruction: Optional[str] = None,
    previous_commit_message: Optional[str] = None,
) -> CommitMessage:
    """Generate a git commit message based on the given diff.

    Args:
        diff(str): git diff
        instruction(Optional[str]): additional instruction. Defaults to None.
        previous_commit_message(Optional[str]): previous commit message. At the first
            time, it's usually empty. It always uses when you are improving the
            commit message or providing feedback. Defaults to None.

    Returns:
        str: git commit message with ai generated.
    """
    pass


def check_version_before_command(f: Callable) -> Callable:
    """Decorator to check version before executing any command."""
    pass


@app.command(name="config")
@check_version_before_command
def config_command(from_init: bool = False):
    """Open the config file in the default editor."""
    pass


@app.command(name="init")
@check_version_before_command
def init_command():
    """Add command into git config"""
    pass


@app.command(name="info")
@check_version_before_command
def info_command():
    """Display detailed information about the current git repository."""
    pass


@app.command(name="commit")
@check_version_before_command
def commit_command(
    instruction: Optional[str] = typer.Option(
        None, help="Additional instruction for commit message generation"
    ),
    previous_commit_message: Optional[str] = typer.Option(
        None, help="Previous commit message to refine"
    ),
):
    """Generate a git commit message based on the staged changes and commit the
    changes.

    If you want to commit the changes with the generated commit message, please
    select "yes". If you want to retry the commit message generation, please
    select "retry". If you want to retry the commit message generation with new
    feedback, please select "retry by feedback". If you want to exit the commit
    process, please select "exit".
    """
    pass


@app.command(name="help")
@check_version_before_command
def help_command():
    """Show help message"""
    pass


if __name__ == "__main__":
    app()
