import os

ENTRY = """MIRA LOCK: same face/style/light, reusable
FACE verbatim:Mira,34,Indonesian botanist;oval-long,jaw=.72 cheek;almond brown eyes 1 eye-width apart,hooded;straight thick brows,6mm scar left tail;straight nose,round tip;mouth=.38 face,full lower lip;warm brown skin,pores,3mm mole 8mm below right mouth;black wavy centre-part,low widow's-peak hairline.
STYLE+LIGHT verbatim:35mm film still,fine grain;teal shadows/amber highlights,muted green,no neon;key diffused window-left 3200K;cool rim right hair;low contrast,lifted blacks.
TEMPLATE:[FACE]+[STYLE+LIGHT]+{SCENE=greenhouse}{POSE=3/4,hands on specimen}{WARDROBE=indigo+apron}{CAMERA=50mm f/2.8};edit {} only;swap [FACE]=new character.
SCENES same locks:1 greenhouse orchids;2 rainy market,leaf bundle,amber key left;3 night lab microscope,lamp=window left 3200K.
CHECK pass/fail:mole+scar?eye-gap/brows same?shadow/rim right?teal-amber,no magenta creep?fine grain,no plastic/blotch?hands 5 fingers?FAIL:rerun seed+face ref,tighten lock.
"""


def main():
    text = ENTRY.strip() + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(path, len(text))


if __name__ == "__main__":
    main()
