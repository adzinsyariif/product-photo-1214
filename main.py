import os

TEMPLATE = (
    "FORMULA (swap []): Studio e-commerce photo of "
    "[PRODUCT: name+material/color+size], centered, 80% of frame, "
    "on [BACKGROUND: seamless matte-white sweep], "
    "[ANGLE: eye-level 15° three-quarter], "
    "[LENS: 85mm, f/8, fully sharp], "
    "[LIGHTING: softbox 45° left, bounce right, faint top rim], "
    "[STYLE: premium catalog, true color]; square crop, label to camera, "
    "soft shadow, crisp detail, no props/hands/glare/distortion."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of a 250ml matte amber-glass serum "
    "bottle, black dropper, centered, 80% of frame, on seamless "
    "matte-white sweep, eye-level 15° three-quarter, 85mm f/8 fully "
    "sharp, softbox 45° left, bounce right, faint top rim, premium "
    "catalog, true color; square crop, label to camera, soft shadow, "
    "crisp detail, no props/hands/glare/distortion."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEMPLATE + "\n" + EXAMPLE + "\n")
