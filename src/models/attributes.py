from enum import Enum


class Attribute(Enum):
    # TODO: Work out how to type `value` correctly so it inherits from the current class properly
    @classmethod
    def get_decimal_value(cls, value: "Attribute") -> int:
        return cls._member_names_.index(value.name)


class AreaType(Attribute):
    NONE = "none"
    CONE_15 = "cone(15)"
    CONE_30 = "cone(30)"
    CONE_40 = "cone(40)"
    CONE_60 = "cone(60)"
    CUBE_10 = "cube(10)"
    CUBE_100 = "cube(100)"
    CUBE_15 = "cube(15)"
    CUBE_150 = "cube(150)"
    CUBE_20 = "cube(20)"
    CUBE_200 = "cube(200)"
    CUBE_2550 = "cube(2500)"
    CUBE_30 = "cube(30)"
    CUBE_40 = "cube(40)"
    CUBE_40000 = "cube(40000)"
    CUBE_5 = "cube(5)"
    CUBE_5280 = "cube(5280)"
    CYLINDER_10 = "cylinder(10)"
    CYLINDER_20 = "cylinder(20)"
    CYLINDER_40 = "cylinder(40)"
    CYLINDER_5 = "cylinder(5)"
    CYLINDER_50 = "cylinder(50)"
    CYLINDER_60 = "cylinder(60)"
    LINE_100 = "line(100)"
    LINE_50 = "line(50)"
    LINE_60 = "line(60)"
    LINE_90 = "line(90)"
    SPHERE_10 = "sphere(10)"
    SPHERE_100 = "sphere(100)"
    SPHERE_15 = "sphere(15)"
    SPHERE_20 = "sphere(20)"
    SPHERE_30 = "sphere(30)"
    SPHERE_360 = "sphere(360)"
    SPHERE_40 = "sphere(40)"
    SPHERE_5 = "sphere(5)"
    SPHERE_60 = "sphere(60)"


class DamageType(Attribute):
    NONE = "None"
    ACID = "Acid"
    BLUDGEONING = "Bludgeoning"
    COLD = "Cold"
    FIRE = "Fire"
    FORCE = "Force"
    LIGHTNING = "Lightning"
    NECROTIC = "Necrotic"
    PIERCING = "Piercing"
    POISON = "Poison"
    PSYCHIC = "Psychic"
    RADIANT = "Radiant"
    SLASHING = "Slashing"
    THUNDER = "Thunder"


class Duration(Attribute):
    NONE = "None"
    INSTANTANEOUS = "Instantaneous"
    ONE_HOUR = "1 hour"
    ONE_MINUTE = "1 minute"
    ONE_ROUND = "1 round"
    TEN_DAYS = "10 days"
    TEN_MINUTES = "10 minutes"
    ONE_DAY = "24 hours"
    THIRTY_DAYS = "30 days"
    SEVEN_DAYS = "7 days"
    EIGHT_HOURS = "8 hours"
    SPECIAL = "Special"
    UNTIL_DISPELLED = "Until dispelled"
    UP_TO_1_HOUR = "Up to 1 hour"
    UP_TO_1_MINUTE = "Up to 1 minute"
    UP_TO_1_ROUND = "Up to 1 round"
    UP_TO_10_MINUTES = "Up to 10 minutes"
    UP_TO_2_HOURS = "Up to 2 hours"
    UP_TO_24_HOURS = "Up to 24 hours"
    UP_TO_8_HOURS = "Up to 8 hours"


class Level(Attribute):
    BLANK = "blank"
    ZERO = 0
    ONE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9


class Range(Attribute):
    NONE = "none"
    ONE_MILE = "1 mile"
    TEN_FEET = "10 feet"
    HUNDRED_FEET = "100 feet"
    HUNDRED_TWENTY_FEET = "120 feet"
    HUNDRED_FIFTY_FEET = "150 feet"
    THIRTY_FEET = "30 feet"
    THREE_HUNDRED_FEET = "300 feet"
    FIVE_FEET = "5 feet"
    FIVE_HUNDRED_FEET = "500 feet"
    FIVE_HUNDRED_MILES = "500 miles"
    SIXTY_FEET = "60 feet"
    NINETY_FEET = "90 feet"
    SELF = "self"
    SIGHT = "sight"
    SPECIAL = "special"
    TOUCH = "touch"
    UNLIMITED = "unlimited"


class School(Attribute):
    BLANK = "Blank"
    ABJURATION = "Abjuration"
    CONJURATION = "Conjuration"
    DIVINATION = "Divination"
    ENCHANTMENT = "Enchantment"
    EVOCATION = "Evocation"
    ILLUSION = "Illusion"
    NECROMANCY = "Necromancy"
    TRANSMUTATION = "Transmutation"
