import logging
from collections.abc import Callable
from dataclasses import dataclass

import matplotlib.pyplot as plt
import numpy as np
from numpy.typing import NDArray
from pydantic import BaseModel

from src.spellwriting.necklaces import default_generation
from src.spellwriting import bases, line_shapes
from src.models import attributes


logger = logging.getLogger(__file__)


class SpellDefinitionError(Exception):
    pass


class SpellInput(BaseModel):
    """Class for custom inputting of spell data. Usually use the argparse object but this lets you do it in a code way"""

    level: attributes.Level
    school: attributes.School
    damage_type: attributes.DamageType
    aoe: attributes.AreaType
    range: attributes.Range
    duration: attributes.Duration
    concentration: bool = False
    ritual: bool = False
    spell_name: str = "Test"


@dataclass
class BinaryAtts:
    level: NDArray
    school: NDArray
    damage_type: NDArray
    aoe: NDArray
    range: NDArray
    duration: NDArray

    @classmethod
    def from_binary_array(cls, binary_array: NDArray) -> "BinaryAtts":
        return cls(
            level=binary_array[0],
            school=binary_array[1],
            damage_type=binary_array[2],
            aoe=binary_array[3],
            range=binary_array[4],
            duration=binary_array[5],
        )


# TODO: Add a pydantic settings class to control more of this behaviour
class Spell:
    atts = [
        attributes.Level,
        attributes.School,
        attributes.DamageType,
        attributes.AreaType,
        attributes.Range,
        attributes.Duration,
    ]

    def __init__(
        self,
        input_obj: SpellInput,
        base_fn: Callable = bases.polygon,
        line_fn: Callable = line_shapes.straight,
        override_dict=None,
        base_kwargs=None,
        line_kwargs=None,
        ignore_atts=False,
    ):
        self.__name__ = input_obj.spell_name
        self.ignore_atts = ignore_atts
        self.level = input_obj.level
        self.school = input_obj.school
        self.damage_type = input_obj.damage_type
        self.aoe = input_obj.aoe
        self.range = input_obj.range
        self.duration = input_obj.duration
        self.concentration = input_obj.concentration
        self.ritual = input_obj.ritual
        self.att_strs = [
            self.level,
            self.school,
            self.damage_type,
            self.aoe,
            self.range,
            self.duration,
            self.concentration,
            self.ritual,
        ]

        self.base_fn = base_fn
        self.base_kwargs = base_kwargs or []
        self.line_fn = line_fn
        self.line_kwargs = line_kwargs or []
        self.override_dict = override_dict or {}
        self._binary_array = None
        self.binary_atts = BinaryAtts.from_binary_array(self.binary_array)

    @property
    def n_att(self):
        return len(self.atts)

    @property
    def n_pol(self):
        return (2 * self.n_att) + 1

    @property
    def binary_array(self):
        """Property to generate and lazily cache the binary array"""
        array = self.get_binary_values()
        if self._binary_array is None:
            self._binary_array = array
        return self._binary_array

    # TODO: Should this be done with a smarter data structure?
    def get_decimal_values(self) -> np.ndarray:
        decimal_array = np.zeros(self.n_att)
        override_keys = list(self.override_dict.keys())

        for i, attribute in enumerate(self.atts):
            if attribute in override_keys:
                decimal_array[i] = self.override_dict[self.atts[i]]
            else:
                attribute_value = self.att_strs[i]
                decimal_array[i] = attribute.get_decimal_value(attribute_value)
        return decimal_array

    # TODO: Work out what actually needs setting on the class, and what we can drop
    def get_binary_values(self) -> np.ndarray:
        binary_values = default_generation()
        binary_array = np.zeros((self.n_att, self.n_pol), dtype=int)
        override_keys = list(self.override_dict.keys())
        for i, attribute in enumerate(self.atts):
            if attribute in override_keys:
                binary_array[i] = self.override_dict[self.atts[i]]
            else:
                # This should be a method, how do we best link the Attribute class and the set value
                attribute_value = self.att_strs[i]
                binary_array[i] = binary_values[
                    attribute.get_decimal_value(attribute_value)
                ]

        return binary_array

    def get_connection_array(self) -> np.ndarray:
        """convert usual binary into an array that tells you which dots are connected"""
        connections_array = np.zeros((self.n_pol, self.n_pol))
        k = 0
        for i in range(self.n_att):
            k += 1
            for j in range(self.n_pol):
                if self.binary_array[i, j] == 1:
                    connections_array[j, (j + k) % self.n_pol] += 1

        return connections_array

    def draw_all_paths(
        self, x_vals, y_vals, axs, all_ls="--", all_c="k", all_alpha=0.7, all_lw=0.5
    ):
        # loop for all k
        for k in range(1, self.n_att + 1):
            for i in range(self.n_pol):
                p = [x_vals[i], y_vals[i]]
                q = [x_vals[(i + k) % self.n_pol], y_vals[(i + k) % self.n_pol]]
                line_x, line_y = self.line_fn(p, q, *self.line_kwargs)
                axs.plot(
                    line_x, line_y, ls=all_ls, color=all_c, alpha=all_alpha, lw=all_lw
                )

    # TODO: Main method to investigate and refactor
    def draw(
        self,
        annotate: bool = False,
        show_all_paths: bool = False,
        save_name: str = "output.png",
        output_dpi: int = 200,
        axs=None,
        dot_color: str = "k",
        cmap: str = "magma",
        line_color: str = "darkred",
        dot_size: int = 50,
        legend_fontsize: int = 10,
        legend_anchor=(1, 0.75),
        show_name: bool = False,
        transparent: bool = False,
    ):
        if (self.n_att, self.n_pol) != self.binary_array.shape:
            logger.warning("Spell definition is invalid. Exiting...")
            raise SpellDefinitionError(
                "The number of attributes and polynomials don't match the shape of the binary array"
            )

        cmap = plt.get_cmap(cmap)
        x_vals, y_vals = self.base_fn(self.n_pol, *self.base_kwargs)

        if axs is None:
            fig, axs = plt.subplots(1, 1)
        else:
            fig = plt.gcf()  # noqa: F841
        axs.set_aspect("equal")

        # draw the points
        axs.scatter(x_vals[0], y_vals[0], color=dot_color, marker="o", s=dot_size)
        axs.scatter(
            x_vals[1:],
            y_vals[1:],
            color=dot_color,
            marker="o",
            s=dot_size,
            facecolors="none",
        )

        if show_all_paths:
            self.draw_all_paths(x_vals, y_vals, axs)

        for i in range(self.n_att):
            k = i + 1
            if annotate:
                color = cmap(0.9 * i / self.n_att)
            else:
                color = line_color
            labelled = False
            for j, elem in enumerate(self.binary_array[i]):
                if elem == 1:
                    # if element is 1
                    P = [x_vals[j], y_vals[j]]
                    Q = [x_vals[(j + k) % self.n_pol], y_vals[(j + k) % self.n_pol]]
                    line_x, line_y = self.line_fn(P, Q, *self.line_kwargs)

                    axs.plot(
                        line_x,
                        line_y,
                        ls="-",
                        lw=2,
                        color=color,
                        label=self.att_strs[i] if (not labelled) and annotate else None,
                        zorder=0,
                    )
                    labelled = True

        if self.concentration:
            axs.plot(0, 0, "", markersize=10, marker=".", color=dot_color)
        if self.ritual:
            axs.plot(
                0,
                0,
                "",
                markersize=20,
                marker="o",
                color=dot_color,
                mfc="none",
                linewidth=20,
            )
        if annotate:
            axs.legend(fontsize=legend_fontsize, bbox_to_anchor=legend_anchor)
        # save_figure
        axs.set_axis_off()
        if show_name:
            axs.set_title(self.__name__)
        if save_name is not None:
            plt.savefig(
                save_name, dpi=output_dpi, bbox_inches="tight", transparent=transparent
            )
        else:
            plt.show()


if __name__ == "__main__":
    test_inp = SpellInput(
        level=attributes.Level.THREE,
        school=attributes.School.EVOCATION,
        damage_type=attributes.DamageType.FIRE,
        aoe=attributes.AreaType.SPHERE_20,
        range=attributes.Range.HUNDRED_FIFTY_FEET,
        duration=attributes.Duration.INSTANTANEOUS,
        spell_name="Fireball",
    )

    test_obj = Spell(test_inp)
    print(test_obj.binary_array)
    # test_obj.binary_array = np.zeros((test_obj.n_att,test_obj.n_pol))
    # test_obj.binary_array[0] = np.array([0,0,0,0,1])
    test_obj.draw(
        save_name="fireball.png",
        show_all_paths=True,
        annotate=False,
        show_name=True,
        transparent=True,
    )
