"""The chance a new brand starts from (references/design.md). Pure: a source of
chance in, a draw out.

Agents that choose freely come back to the same few colours, letters and flat
surfaces, each time with a good reason, and written advice against it changed
nothing (docs/research/designing-by-instructions.md). A starting point nobody
chose does. The draw says where on the colour circle to begin and names no
colour: what it becomes is found in the project (D-18).
"""
from collections import namedtuple

LIGHT = ("nearly white", "pale", "middle", "deep", "nearly black")
STRENGTH = ("barely coloured", "softly coloured", "fully coloured")
LETTERS = "ABCDEFGHIJKLMNOPRSTUVYZ"  # Q, W and X begin too few families
SURFACES = (
    "flat: clean shapes, no light",
    "layered: sheets that lie on each other, with the soft shadow a real sheet throws",
    "lit: solid things with light from one side, shading and reflections",
    "translucent: light passing through glass, water, film or skin",
    "tactile: a material you could touch, with its grain, weave, wear or print",
)

Ground = namedtuple("Ground", "light strength hue")
Draw = namedtuple("Draw", "grounds letters surfaces")


def draw(chance):
    """One project's draw. chance is a random.Random or SystemRandom."""
    grounds = [Ground(light, chance.choice(STRENGTH), chance.randrange(360)) for light in chance.sample(LIGHT, 3)]
    return Draw(grounds, sorted(chance.sample(LETTERS, 3)), chance.sample(SURFACES, 2))


def text(d):
    grounds = "\n".join("%d. %s, %s, at about %d degrees on the OKLCH hue circle" % (i, *g) for i, g in enumerate(d.grounds, 1))
    return ("Drawn by chance for this project.\n\nGround, in order:\n%s\n\nThe heading family's name begins with one of: %s\n\nSurface, one of:\n%s\n"
            % (grounds, ", ".join(d.letters), "\n".join("- " + s for s in d.surfaces)))
