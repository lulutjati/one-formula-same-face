"""Write the entry text for the make.fun judge."""

import os

TEXT = 'LOCKED FORMULA - Mira, 34\nFACE (verbatim, never edit): oval face, wide-set dark-brown eyes, straight thick brows, short straight nose, full lower lip, mole on left cheek, warm tan skin, visible pores, black centre-part bob to jaw.\nSTYLE+LIGHT (verbatim): matte gouache editorial illustration, grainy paper, palette teal/rust/cream/ink only; soft key upper-left, faint rust rim right, low contrast, warm 3800K, no gloss.\nTEMPLATE: [FACE]+[STYLE+LIGHT], [SCENE=rainy tram stop], [POSE=standing, chin up], [WARDROBE=rust coat], [CAMERA=50mm waist-up, eye-level]. Change only slots; paste FACE+STYLE first, unchanged.\nSCENES, same Mira: 1) rainy tram stop, rust coat, holding timetable; 2) night-market stall, teal apron, laughing; 3) cabin porch, cream sweater, holding mug. Same mole, bob, key, rim in all.\nCHECK pass/fail: mole left? eye spacing, brows, bob same? key upper-left + rust rim? only 4 colours? gouache grain, no gloss? hands five fingers? Any NO: regenerate; never rewrite FACE.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
