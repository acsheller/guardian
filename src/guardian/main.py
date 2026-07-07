"""Command-line interface for Guardian."""

import typer

app = typer.Typer(add_completion=False, help="Guardian command-line interface.")


@app.callback(invoke_without_command=True)
def root(ctx: typer.Context) -> None:
    """Run the Guardian CLI."""
    if ctx.invoked_subcommand is None:
        typer.echo("Guardian")


def main() -> None:
    """Execute the Guardian Typer application."""
    # TODO: Wire CLI commands into the application as Guardian capabilities grow.
    app()
