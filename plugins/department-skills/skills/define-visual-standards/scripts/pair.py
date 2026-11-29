"""Measure one solid sRGB text/surface pairing. No external packages required."""
import argparse
import re


def parse_hex(value):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise argparse.ArgumentTypeError("use a six-digit color such as #123abc")
    return tuple(int(value[i:i + 2], 16) for i in (1, 3, 5))


def luminance(rgb):
    normalized = [v / 255 for v in rgb]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
              for v in normalized]
    return sum(v * w for v, w in zip(linear, (0.2126, 0.7152, 0.0722)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("background", type=parse_hex, help="opaque background")
    parser.add_argument("foreground", type=parse_hex)
    parser.add_argument("opacity", nargs="?", type=float, default=1)
    args = parser.parse_args()
    if not 0 <= args.opacity <= 1:
        parser.error("foreground opacity must be between zero and one")
    # Round to 8-bit display channels only after compositing the full pair.
    visible = tuple(int(fg * args.opacity + bg * (1 - args.opacity) + 0.5)
                    for bg, fg in zip(args.background, args.foreground))
    dark, light = sorted((luminance(visible), luminance(args.background)))
    rendered = "#" + "".join(f"{v:02X}" for v in visible)
    print(f"Effective foreground {rendered}; contrast {(light + 0.05) / (dark + 0.05):.3f}:1")
