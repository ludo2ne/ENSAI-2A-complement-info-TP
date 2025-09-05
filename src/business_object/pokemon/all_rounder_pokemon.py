
from business_object.pokemon.abstract_pokemon import AbstractPokemon


class AllRounderPokemon(AbstractPokemon):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, type_pk="All rounder", **kwargs)

    def get_pokemon_attack_coef(self) -> float:
        """
        Compute a damage multiplier related to the AllRounderPokemon type.

        Returns :
            float : the multiplier
        """
        return 1 + (self.sp_atk_current + self.sp_def_current) / 200
