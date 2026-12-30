import typer

from src.spellwriting import main as spells

app = typer.Typer()
app.add_typer(spells.app, name="spells")

if __name__ == "__main__":
    app()
