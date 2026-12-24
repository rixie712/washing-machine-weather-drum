import os

# The machine is not apologising. One ankle sock went in during Spin,
# and the pocket tissues shredded through the drum like a storm front.
# A specific grudge, a specific cycle, and the weather it now lives in.
LINE = (
    "I swallowed the ankle sock during Spin; your pocket tissues "
    "keep turning my drum into weather."
)

# Normalise whitespace so stray double spaces or line breaks from a
# future edit cannot sneak into the submitted line.
LINE = " ".join(LINE.split())

# The brief caps the line at 160 characters; fail loudly rather than
# ship an entry the gate would refuse.
assert LINE, "entry must not be empty"
assert len(LINE) <= 160, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    # Exactly one trailing newline, whatever the line ends with.
    f.write(LINE.rstrip() + "\n")
