#!/usr/bin/env python3
"""Write the 32 level files (assets/levels/*.json) and index.json.

Level BPM must equal its music's BPM: the beat clock reads the music position.
Run:  python3 scripts/make_levels.py
"""
import json
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "levels"
MUSIC = {"bgm_calm.ogg": 70, "bgm_garden.ogg": 75, "bgm_workshop_01.ogg": 80, "bgm_workshop_02.ogg": 90,
         "bgm_parade.ogg": 100}
SYMBOL = {"red": "circle", "blue": "square", "yellow": "star", "green": "triangle"}
TOYS = ["car", "ball", "block", "duck"]
SIZE_TOYS = ["teddy", "drum", "boat", "rocket"]
FRUITS = ["apple", "banana", "grapes", "strawberry", "pear", "orange"]
VEGS = ["carrot", "broccoli", "corn", "eggplant", "peas", "potato"]


def colour_bins(cs):
    return [{"id": c, "symbol": SYMBOL[c], "image": f"bins/bin_{c}.png"} for c in cs]


def colour_items(cs):
    return [{"id": f"{t}_{c}", "bin": c, "image": f"items/{t}_{c}.png"} for c in cs for t in TOYS]


def size_items():
    return ([{"id": f"{t}_big", "bin": "big", "image": f"items/{t}.png", "scale": 1.0} for t in SIZE_TOYS]
            + [{"id": f"{t}_small", "bin": "small", "image": f"items/{t}.png", "scale": 0.58} for t in SIZE_TOYS])


def shape_items(kinds):
    return [{"id": f"{k}_{c}", "bin": k, "image": f"items/shape_{k}_{c}.png"} for k in kinds for c in SYMBOL]


def food_items():
    return ([{"id": f, "bin": "fruit", "image": f"items/{f}.png"} for f in FRUITS]
            + [{"id": v, "bin": "veg", "image": f"items/{v}.png"} for v in VEGS])


COUNT_TOYS = {"duck": "yellow", "ball": "red", "car": "blue"}
COUNT_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}


def count_bins(ns):
    return [{"id": COUNT_WORDS[n], "symbol": COUNT_WORDS[n], "image": f"bins/bin_{COUNT_WORDS[n]}.png"} for n in ns]


def count_items(ns):
    """Cards showing one, two or three of the same toy (world 5: counting)."""
    return [{"id": f"count_{t}_{n}", "bin": COUNT_WORDS[n], "image": f"items/count_{t}_{n}.png"} for n in ns for t in COUNT_TOYS]


SIZE_BINS = [{"id": "big", "symbol": "big", "image": "bins/bin_big.png"},
             {"id": "small", "symbol": "small", "image": "bins/bin_small.png"}]
FOOD_BINS = [{"id": "fruit", "symbol": "apple", "image": "bins/bin_fruit.png"},
             {"id": "veg", "symbol": "carrot", "image": "bins/bin_veg.png"}]


def shape_bins(kinds):
    return [{"id": k, "symbol": k, "image": f"bins/bin_{k}.png"} for k in kinds]


def picture_bins(spec):
    """Bins drawn with a picture plaque (v1.2 worlds): [(id, symbol)]."""
    return [{"id": b, "symbol": sym, "image": f"bins/bin_{b}.png"} for b, sym in spec]


def picture_items(groups):
    """{bin_id: [item names]} -> items using items/<name>.png."""
    return [{"id": name, "bin": b, "image": f"items/{name}.png"} for b, names in groups.items() for name in names]


ANIMALS = {"land": ["cow", "cat", "goat"], "water": ["fish", "crab", "octopus"], "sky": ["bird", "butterfly", "bee"]}
VEHICLES = {"road": ["bus", "bicycle", "truck"], "sea": ["boat", "ship", "submarine"], "air": ["plane", "helicopter", "balloon"]}
OPPOSITES = {"hot": ["teacup", "soup", "campfire"], "cold": ["icecream", "snowman", "icecubes"],
             "day": ["sun", "kite", "rainbow"], "night": ["moon", "stars", "owl"]}
INSTRUMENTS = {"hit": ["drum", "tabla", "xylophone"], "blow": ["flute", "trumpet", "whistle"],
               "shake": ["maracas", "tambourine", "handbell"]}
BIN_SYMBOLS = {"land": "hill", "water": "waves", "sky": "cloud", "road": "road", "sea": "waves", "air": "plane-cloud",
               "hot": "flame", "cold": "snowflake", "day": "sun", "night": "moon", "hit": "mallet", "blow": "wind",
               "shake": "maraca"}


def world_level(i, lid, world, groups, keys, music, belt, count, prompt, sticker, **kw):
    sub = {k: groups[k] for k in keys}
    return level(i, lid, world, "category", music, belt, count, prompt,
                 picture_bins([(k, BIN_SYMBOLS[k]) for k in keys]), picture_items(sub), sticker=f"items/{sticker}.png", **kw)


def level(i, lid, world, sort_by, music, belt, count, prompt, bins, items, practice=False, spawn=4, max_on=3, **extra):
    return {"id": lid, "index": i, "world": world, "sortBy": sort_by, "music": music, "bpm": MUSIC[music],
            "beltSpeed": belt, "practiceTaps": practice, "voicePrompt": prompt, "spawnEveryBeats": spawn,
            "maxOnBelt": max_on, "itemCount": count, "bins": bins, "items": items, **extra}


LEVELS = [
    level(1, "colour_01", 1, "colour", "bgm_calm.ogg", 70, 10, "vo_prompt_colour", colour_bins(["red", "blue"]),
          colour_items(["red", "blue"]), practice=True, max_on=2),
    level(2, "colour_02", 1, "colour", "bgm_calm.ogg", 80, 10, "vo_prompt_colour", colour_bins(["red", "blue"]),
          colour_items(["red", "blue"])),
    level(3, "colour_03", 1, "colour", "bgm_calm.ogg", 80, 12, "vo_prompt_colour",
          colour_bins(["red", "blue", "yellow"]), colour_items(["red", "blue", "yellow"])),
    level(4, "size_01", 2, "size", "bgm_calm.ogg", 70, 10, "vo_prompt_size", SIZE_BINS, size_items(),
          practice=True, max_on=2),
    level(5, "size_02", 2, "size", "bgm_workshop_01.ogg", 85, 10, "vo_prompt_size", SIZE_BINS, size_items()),
    level(6, "size_03", 2, "size", "bgm_workshop_01.ogg", 90, 12, "vo_prompt_size", SIZE_BINS, size_items()),
    level(7, "shape_01", 3, "shape", "bgm_workshop_01.ogg", 80, 10, "vo_prompt_shape",
          shape_bins(["circle", "square"]), shape_items(["circle", "square"]), practice=True, max_on=2),
    level(8, "shape_02", 3, "shape", "bgm_workshop_01.ogg", 85, 12, "vo_prompt_shape",
          shape_bins(["circle", "square", "triangle"]), shape_items(["circle", "square", "triangle"])),
    level(9, "shape_03", 3, "shape", "bgm_workshop_01.ogg", 95, 12, "vo_prompt_shape",
          shape_bins(["circle", "square", "triangle"]), shape_items(["circle", "square", "triangle"])),
    level(10, "food_01", 4, "category", "bgm_workshop_01.ogg", 90, 10, "vo_prompt_food", FOOD_BINS, food_items()),
    level(11, "food_02", 4, "category", "bgm_workshop_02.ogg", 100, 12, "vo_prompt_food", FOOD_BINS, food_items()),
    level(12, "pattern_01", 4, "pattern", "bgm_workshop_02.ogg", 90, 10, "vo_prompt_pattern", FOOD_BINS, food_items(),
          pattern=["fruit", "veg"]),
    # Pattern pack (world 4): colours, then longer A-B-B and A-A-B patterns.
    level(13, "pattern_02", 4, "pattern", "bgm_workshop_01.ogg", 85, 10, "vo_prompt_pattern",
          colour_bins(["red", "blue"]), colour_items(["red", "blue"]), pattern=["red", "blue"]),
    level(14, "pattern_03", 4, "pattern", "bgm_workshop_02.ogg", 90, 12, "vo_prompt_pattern", FOOD_BINS, food_items(),
          pattern=["fruit", "veg", "veg"]),
    level(15, "pattern_04", 4, "pattern", "bgm_workshop_02.ogg", 95, 12, "vo_prompt_pattern",
          shape_bins(["circle", "square"]), shape_items(["circle", "square"]), pattern=["circle", "circle", "square"]),
    # World 5: counting. Bins show one, two or three dots; cards show that many toys.
    level(16, "count_01", 5, "count", "bgm_calm.ogg", 70, 10, "vo_prompt_count", count_bins([1, 2]), count_items([1, 2]),
          practice=True, max_on=2),
    level(17, "count_02", 5, "count", "bgm_workshop_01.ogg", 80, 12, "vo_prompt_count", count_bins([1, 2, 3]),
          count_items([1, 2, 3])),
    level(18, "count_03", 5, "count", "bgm_workshop_02.ogg", 90, 12, "vo_prompt_count", count_bins([1, 2, 3]),
          count_items([1, 2, 3])),
    level(19, "count_04", 5, "count", "bgm_workshop_01.ogg", 80, 12, "vo_prompt_count_more", count_bins([2, 3, 4]),
          count_items([2, 3, 4]), sticker="items/count_ball_4.png"),
    level(20, "count_05", 5, "count", "bgm_workshop_02.ogg", 90, 12, "vo_prompt_count_more", count_bins([3, 4, 5]),
          count_items([3, 4, 5]), sticker="items/count_duck_5.png"),
    # World 6: Animal Friends - where animals live.
    world_level(21, "animals_01", 6, ANIMALS, ["land", "water"], "bgm_garden.ogg", 75, 10, "vo_prompt_animals", "cow", max_on=2),
    world_level(22, "animals_02", 6, ANIMALS, ["land", "sky"], "bgm_garden.ogg", 80, 10, "vo_prompt_animals", "bird"),
    world_level(23, "animals_03", 6, ANIMALS, ["land", "water", "sky"], "bgm_workshop_01.ogg", 85, 12, "vo_prompt_animals", "octopus"),
    # World 7: Things That Go - road, water, air.
    world_level(24, "vehicles_01", 7, VEHICLES, ["road", "sea"], "bgm_workshop_01.ogg", 80, 10, "vo_prompt_vehicles", "bus", max_on=2),
    world_level(25, "vehicles_02", 7, VEHICLES, ["road", "air"], "bgm_parade.ogg", 90, 10, "vo_prompt_vehicles", "plane"),
    world_level(26, "vehicles_03", 7, VEHICLES, ["road", "sea", "air"], "bgm_parade.ogg", 95, 12, "vo_prompt_vehicles", "submarine"),
    # World 8: Opposites - hot/cold, day/night, then all four.
    world_level(27, "opposites_01", 8, OPPOSITES, ["hot", "cold"], "bgm_calm.ogg", 75, 10, "vo_prompt_hotcold", "icecream", max_on=2),
    world_level(28, "opposites_02", 8, OPPOSITES, ["day", "night"], "bgm_garden.ogg", 80, 10, "vo_prompt_daynight", "moon"),
    world_level(29, "opposites_03", 8, OPPOSITES, ["hot", "cold", "day", "night"], "bgm_workshop_02.ogg", 85, 12,
                "vo_prompt_opposites", "snowman"),
    # World 9: Music Makers - how an instrument is played.
    world_level(30, "music_01", 9, INSTRUMENTS, ["hit", "blow"], "bgm_parade.ogg", 85, 10, "vo_prompt_music", "xylophone", max_on=2),
    world_level(31, "music_02", 9, INSTRUMENTS, ["hit", "shake"], "bgm_workshop_02.ogg", 90, 10, "vo_prompt_music", "maracas"),
    world_level(32, "music_03", 9, INSTRUMENTS, ["hit", "blow", "shake"], "bgm_parade.ogg", 95, 12, "vo_prompt_music", "trumpet"),
]

# Album stickers for the original 18 levels (the newer levels set theirs inline).
STICKERS = {"colour_01": "car_red", "colour_02": "duck_blue", "colour_03": "ball_yellow", "size_01": "teddy", "size_02": "rocket", "size_03": "boat", "shape_01": "shape_circle_red", "shape_02": "shape_square_green", "shape_03": "shape_triangle_blue", "food_01": "apple", "food_02": "carrot", "pattern_01": "banana", "pattern_02": "block_red", "pattern_03": "broccoli", "pattern_04": "shape_circle_yellow", "count_01": "count_duck_1", "count_02": "count_ball_2", "count_03": "count_car_3"}
for _lv in LEVELS:
    if "sticker" not in _lv:
        _lv["sticker"] = f"items/{STICKERS[_lv['id']]}.png"

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for lv in LEVELS:
        (OUT / f"{lv['id']}.json").write_text(json.dumps(lv, indent=2, ensure_ascii=False) + "\n")
    (OUT / "index.json").write_text(json.dumps({"levels": [lv["id"] for lv in LEVELS]}, indent=2) + "\n")
    print(f"wrote {len(LEVELS)} levels")
