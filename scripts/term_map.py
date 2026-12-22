"""Deterministic Cantonese car-shop term mapping extracted from the Dify Code node."""

import re

TERM_MAP: dict[str, str] = {
    "cam 帶": "timing belt",
    "cam帶": "timing belt",
    "cam 濕": "camshaft",
    "cam濕": "camshaft",
    "三星針": "float valve",
    "乸遮": "piston seizure",
    "偈油": "engine oil",
    "偈油泵": "oil pump",
    "偈油燈": "oil pressure lamp",
    "偈油錶": "oil pressure gauge",
    "偈油隔": "oil filter",
    "分火（八爪魚）": "distributor",
    "司筒": "cylinder liner",
    "吸必打": "carburetor",
    "哇佬": "valve",
    "哪遮": "piston seizure",
    "啤令": "bearing",
    "啦遮": "piston seizure",
    "喇遮": "piston seizure",
    "士必子": "ignition switch",
    "快子躉": "tappet",
    "杯士": "bushing",
    "架冷濕": "crankshaft",
    "水泵": "water pump",
    "水温錶": "water temp gauge",
    "水滾": "over heat",
    "水箱": "radiator",
    "水箱水": "coolant",
    "水膽": "thermostat",
    "油壓錶": "oil pressure gauge",
    "油缸": "fuel tank",
    "油門": "throttle valve",
    "波箱油": "gear oil",
    "火位": "timing",
    "火咀": "spark plug",
    "火咀線、蓋佬線": "high tension cord",
    "白金": "contact breaker",
    "盤": "cylinder",
    "盤頂": "cylinder head",
    "盤頂淨口": "cylinder head gasket",
    "老鼠仔": "rotor arm",
    "蓋佬": "ignition coil",
    "豬仔腳": "connecting rod",
    "遮": "piston",
    "遮呤": "piston rings",
    "那遮": "piston seizure",
    "電油喉": "fuel hose",
    "電油泵": "fuel pump",
    "電油錶": "fuel gauge",
    "電油隔": "fuel filter",
    "風 choke": "choke valve",
    "風choke": "choke valve",
    "攝嘩佬": "valve clearance adjustment",
    "令梗": "wrench",
    "磅尺": "torque wrench",
    "扑頭": "socket",
    "啦啦扑": "ratchet wrench",
}

_SORTED_KEYS = sorted(TERM_MAP.keys(), key=len, reverse=True)
_PATTERN = re.compile("|".join(map(re.escape, _SORTED_KEYS)))


def main(user_query: str) -> dict[str, str]:
    """Replace Cantonese garage terms with English equivalents using longest-match-first."""
    replaced_query = _PATTERN.sub(
        lambda match: f" {TERM_MAP[match.group(0)]} ",
        user_query,
    )
    return {"processed_query": replaced_query}


if __name__ == "__main__":
    import sys

    query = " ".join(sys.argv[1:]) or "換偈油同偈油隔，盤頂淨口要打幾多磅尺？"
    print(main(query)["processed_query"])
