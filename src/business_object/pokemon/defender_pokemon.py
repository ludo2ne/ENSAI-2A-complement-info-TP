
from business_object.pokemon.abstract_pokemon import AbstractPokemon


class DefenderPokemon(AbstractPokemon):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, type_pk="Defender", **kwargs)

    def get_pokemon_attack_coef(self) -> float:
        """
        Compute a damage multiplier related to the DefenderPokemon type.

        Returns :
            float : the multiplier
        """
        return 1 + (self.attack_current + self.defense_current) / 200
