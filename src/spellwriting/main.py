import typer

from src.spellwriting import spell as sp
from src.models.attributes import Level, School, DamageType, AreaType, Range, Duration

app = typer.Typer()


@app.command()
def array(
    level: Level = Level.THREE,
    school: School = School.EVOCATION,
    damage_type: DamageType = DamageType.FIRE,
    aoe: AreaType = AreaType.SPHERE_20,
    range: Range = Range.HUNDRED_FIFTY_FEET,
    duration: Duration = Duration.INSTANTANEOUS,
    spell_name: str = "Fireball",
):
    spell_input = sp.SpellInput(
        level=level,
        school=school,
        damage_type=damage_type,
        aoe=aoe,
        range=range,
        duration=duration,
        spell_name=spell_name,
    )

    spell_obj = sp.Spell(
        input_obj=spell_input,
    )
    print(spell_obj.binary_array)


@app.command()
def draw(
    level: Level = Level.THREE,
    school: School = School.EVOCATION,
    damage_type: DamageType = DamageType.FIRE,
    aoe: AreaType = AreaType.SPHERE_20,
    range: Range = Range.HUNDRED_FIFTY_FEET,
    duration: Duration = Duration.INSTANTANEOUS,
    spell_name: str = "Fireball",
    save_name: str = "spell_drawing.png",
):
    spell_input = sp.SpellInput(
        level=level,
        school=school,
        damage_type=damage_type,
        aoe=aoe,
        range=range,
        duration=duration,
        spell_name=spell_name,
    )

    spell_obj = sp.Spell(
        input_obj=spell_input,
    )
    spell_obj.draw(
        save_name=save_name,
        show_all_paths=True,
        annotate=False,
        show_name=True,
        transparent=True,
    )


if __name__ == "__main__":
    app()
