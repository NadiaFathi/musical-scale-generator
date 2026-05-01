ref_notes = ["C", "D", "E", "F", "G", "A", "B"]

ref_pitches = [0, 2, 4, 5, 7, 9, 11]

ref = dict(zip(ref_notes, ref_pitches))

def rotate_notes(root: str) -> list:
    idx = ref_notes.index(root)
    return ref_notes[idx:] + ref_notes[:idx]


def change_pitch(pitch: int, acc: str) -> int:
    if acc == "#":
        return pitch + 1
    elif acc == "b":
        return pitch - 1
    elif acc == "x":
        return pitch + 2
    elif acc == "bb":
        return pitch - 2
    return pitch


def apply_accidentals(note: str, diff: int) -> str:
    if diff == 0:
        acc = ""
    elif diff == 1:
        acc = "#"
    elif diff == -1:
        acc = "b"
    elif diff == 2:
        acc = "x"
    elif diff == -2:
        acc = "bb"
    else:
        acc = "?"

    return note + acc


def scale(root: str, scale_type: str) -> list:
    root = root.capitalize()
    scale_type = scale_type.capitalize()

    notes = rotate_notes(root[0])

    root_pitch = change_pitch(ref[root[0]], root[1:])

    if scale_type == "Major":
        pattern = [2, 2, 1, 2, 2, 2]
    elif scale_type == "Minor":
        pattern = [2, 1, 2, 2, 1, 2]

    pitches = [root_pitch]

    for step in pattern:
        pitches.append(pitches[-1] + step)

    result = []

    for note, pitch in zip(notes, pitches):
        diff = (pitch % 12) - ref[note]
        if diff > 6:
            diff -= 12
        elif diff < -6:
            diff += 12
        result.append(apply_accidentals(note, diff))

    return result

solfege_map = {
    "C": "Do",
    "D": "Re",
    "E": "Mi",
    "F": "Fa",
    "G": "Sol",
    "A": "La",
    "B": "Si"
}

def standard_to_solfege(scale):
    result = []
    for note in scale:
        if note[1:]:
            result.append(solfege_map[note[0]] + note[1:])
        else:
            result.append(solfege_map[note[0]])
    return result


def main():
    user_input = input("Enter scale in standard notation: ").split()

    root = user_input[0]
    scale_type = user_input[1]

    print("Standard:", scale(root, scale_type))
    print("Solfege:", standard_to_solfege(scale(root, scale_type)))


if __name__ == "__main__":
    main()