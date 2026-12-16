"""Check Eyelash Sofle position invariants before building the Miryoku firmware."""

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOARD = ROOT / "boards/arm/eyelash_sofle"
CONFIG = ROOT / "config"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    transform = (BOARD / "eyelash_sofle.dtsi").read_text()
    matrix = re.search(r"\bmap\s*=\s*<([^>]+)>", transform)[1]
    positions = [tuple(map(int, rc)) for rc in re.findall(r"RC\((\d+),\s*(\d+)\)", matrix)]
    rows = [sum(r == row for r, _ in positions) for row in range(5)]
    require(rows == [13, 13, 13, 13, 12], f"Unexpected matrix rows: {rows}")
    layout_json = json.loads((CONFIG / "eyelash_sofle.json").read_text())
    keys = layout_json["layouts"]["default_layout"]["layout"]
    require(positions == [(k["row"], k["col"]) for k in keys], "Drawer JSON differs from matrix order")

    source = (CONFIG / "eyelash_sofle.keymap").read_text()
    source = re.sub(r"//[^\n]*", "", source)
    keymap = source.split('compatible = "zmk,keymap";', 1)[1]
    layers = {}
    for name, binding_text in re.findall(r'display-name = "(\w+)";\s*bindings = <([^>]+)>;', keymap):
        bindings = [re.findall(r"&[^&]+", line) for line in binding_text.strip().splitlines()]
        counts = list(map(len, bindings))
        require(counts == rows, f"{name} binding rows {counts} do not match matrix rows {rows}")
        layers[name] = [" ".join(binding.split()) for row in bindings for binding in row]

    expected_layers = ["BASE", "EXTRA", "TAP", "BUTTON", "NAV", "MOUSE", "MEDIA", "NUM", "SYM", "FUN"]
    require(list(layers) == expected_layers, f"Unexpected layer order: {list(layers)}")
    definitions = dict(re.findall(r"^#define L_(\w+)\s+(\d+)$", source, re.M))
    require(definitions == {name: str(i) for i, name in enumerate(expected_layers)},
            "L_* constants do not match keymap order")

    for hand, target, matches_hand in (("left", "RIGHT_POSITIONS", lambda col: col >= 7),
                                       ("right", "LEFT_POSITIONS", lambda col: col < 6)):
        triggers = re.search(rf"^#define {target}\s+([0-9 ]+)$", source, re.M)[1]
        require(list(map(int, triggers.split())) == [i for i, (_, col) in enumerate(positions)
                                                     if matches_hand(col)],
                f"{target} does not match the opposite half's matrix positions")
        hrm = re.search(rf"hrm_{hand}:\s+hrm_{hand}\s*\{{([^}}]*)\}}", source)[1]
        require(f"hold-trigger-key-positions = <{target}>;" in hrm and
                "require-prior-idle-ms = <150>;" in hrm, f"Unexpected HRM settings for {hand}")
        require(f"ALTGR_TAP(altgr_{hand}, {target})" in source, f"AltGr filter changed for {hand}")
    altgr = re.search(r"^#define ALTGR_TAP\b.*?(?=\n\n)", source, re.M | re.S)[0]
    require("require-prior-idle-ms" not in altgr, "AltGr must work without prior idle")

    base = dict(zip(positions, layers["BASE"]))
    thumbs = {3: "L_MEDIA ESC", 4: "L_NAV SPACE", 5: "L_MOUSE TAB",
              8: "L_NUM BSPC", 9: "L_SYM RET", 10: "L_FUN DEL"}
    require(all(base[(4, col)] == f"&thumb_lt {behavior}" for col, behavior in thumbs.items()),
            "Thumb bindings changed")
    require(all(base[(4, col)] == "&kp RALT" for col in (2, 11)), "Missing plain thumb Option/AltGr")
    for col, binding in {1: "hrm_left LCTRL A", 2: "hrm_left LALT R", 3: "hrm_left LGUI S",
                         4: "hrm_left LSHFT T", 9: "hrm_right RSHFT N", 10: "hrm_right RGUI E",
                         11: "hrm_right LALT I", 12: "hrm_right RCTRL O"}.items():
        require(base[(2, col)] == f"&{binding}", f"BASE home-row col {col} is not CAGS")
    require(base[(3, 2)] == "&altgr_left RALT X" and base[(3, 11)] == "&altgr_right RALT DOT",
            "Missing RALT on X or Dot")
    require(base[(3, 1)] == "&kp Z" and base[(3, 12)] == "&kp FSLH",
            "Z and Slash must be plain keys")
    nav = dict(zip(positions, layers["NAV"]))
    require([nav[(2, col)] for col in range(8, 13)] ==
            ["&caps_mode", "&kp LEFT", "&kp DOWN", "&kp UP", "&kp RIGHT"],
            "NAV Caps Word or arrow row changed")
    require([nav[(1, col)] for col in range(1, 6)] ==
            ["&kp LG(Z)", "&kp LG(X)", "&kp LG(C)", "&kp LG(V)", "&kp LG(UP)"],
            "NAV left-hand editing or beginning-of-file shortcut changed")
    require(nav[(3, 4)] == "&kp RET", "NAV D must send Enter")
    mouse = dict(zip(positions, layers["MOUSE"]))
    require([mouse[(1, col)] for col in range(1, 6)] ==
            ["&kp LG(Z)", "&kp LG(X)", "&kp LG(C)", "&kp LG(V)", "&kp LG(LS(Z))"],
            "MOUSE left-hand editing shortcuts changed")
    require(dict(zip(positions, layers["TAP"]))[(4, 0)] == "&go_base", "TAP needs an encoder exit")
    top = [(position, col) for position, (row, col) in enumerate(positions) if row == 0]
    require([layers["BASE"][i] for i, col in top if col != 7] ==
            [f"&kp F{n}" for n in range(13, 25)], "Macro row must be F13–F24 in order")
    require(base[(0, 7)] == "&none", "Extra inner position in the macro row must stay disabled")
    hyper = {(row, 0): row for row in range(1, 4)}
    hyper.update({(row, 13): row + 3 for row in range(1, 4)})
    hyper.update({(4, 1): 7, (4, 12): 8})
    require("#define HYP(key) LC(LA(LS(LG(key))))" in source, "Hyper must emit all four modifiers")
    for name, bindings in layers.items():
        by_position = dict(zip(positions, bindings))
        for position, number in hyper.items():
            expected = "&none"
            if name == "BASE":
                behavior = "thumb_lt L_BUTTON" if position[0] == 4 else "kp"
                expected = f"&{behavior} HYP(F{number})"
            require(by_position[position] == expected, f"{name} {position} must be {expected}")
        require(by_position[(4, 7)] in ("&none", "&trans") and base[(4, 7)] == "&none",
                f"{name} uses the extra inner thumb-row position")
        require(all(by_position[(4, col)] in ("&kp RALT", "&trans") for col in (2, 11)),
                f"{name} overrides dedicated thumb AltGr")
        if name != "BASE":
            require(all(bindings[i] == "&trans" for i, _ in top), f"{name} overrides the macro row")
    miryoku_left = {
        "NUM": ("LBKT N7 N8 N9 RBKT", "SEMI N4 N5 N6 EQUAL", "GRAVE N1 N2 N3 BSLH", "DOT N0 MINUS"),
        "SYM": ("LBRC AMPS STAR LPAR RBRC", "COLON DLLR PRCNT CARET PLUS", "TILDE EXCL AT HASH PIPE", "LPAR RPAR UNDER"),
        "FUN": ("F12 F7 F8 F9 PSCRN", "F11 F4 F5 F6 SLCK", "F10 F1 F2 F3 PAUS", "K_APP SPACE TAB"),
    }
    for name, grid in miryoku_left.items():
        actual = dict(zip(positions, layers[name]))
        for row, labels in enumerate(grid, start=1):
            for col, key in enumerate(labels.split(), start=3 if row == 4 else 1):
                require(actual[(row, col)] == f"&kp {key}", f"{name} ({row},{col}) should be {key}")
    print(f"OK: {len(layers)} layers × {len(positions)} positions, thumb bindings and HRM sides")


if __name__ == "__main__":
    main()
