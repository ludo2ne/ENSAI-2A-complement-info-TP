
from business_object.pokemon.abstract_pokemon import AbstractPokemon


class AttackerPokemon(AbstractPokemon):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, type_pk="Attacker", **kwargs)

    def get_pokemon_attack_coef(self) -> float:
        """
        Compute a damage multiplier related to the AttackerPokemon type.

        Returns :
            float : the multiplier
        """
        return 1 + (self.speed_current + self.attack_current) / 200
