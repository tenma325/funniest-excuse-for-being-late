"""遅刻の言い訳を、真顔で語られる小さな怪談として仕立てる試み。

この一行は、エレベーターが存在しないはずの同乗者のために
扉を開けたままにし、ついでに自分の来歴を一階ずつ聞かせてから
間違った階で降ろすという、誰も反論できないが誰も信じない
朝の出来事を、そのまま上司に報告する場面から生まれた。
言い訳の強さは、謝罪の丁寧さではなく細部の具体性にある。
幽霊という非日常を、扉・階数・降車ミスという日常の部品で
組み立てることで、遅刻者は嘘をついているのではなく
ただ運の悪い目撃者だったのだと思わせる狙いがある。
最後に間違った階で降りる落ちが、遅刻を二重に説明し直す。
"""

from pathlib import Path

ENTRY = "Sorry I'm late — the elevator held the doors for a ghost, then made me watch its entire origin story floor by floor before letting me out on the wrong one."


def elevator_incident_parts(text: str) -> list[str]:
    """Collect the elevator incident in the order it happened.

    The excuse only lands if each absurd beat arrives in
    sequence, so this helper walks the line and gathers the
    held doors, the ghost, the floor-by-floor origin story
    and the wrong-floor exit, returning them in reading
    order for the caller to verify nothing was skipped.
    """
    markers = ["held the doors for a ghost", "origin story", "floor by floor", "wrong one"]
    found: list[str] = []
    cursor = 0
    lowered = text.lower()
    for marker in markers:
        position = lowered.find(marker, cursor)
        if position != -1:
            found.append(marker)
            cursor = position + len(marker)
    return found


def excuse_opens_with_apology(text: str) -> bool:
    """Confirm the line apologises before it explains anything.

    A latecomer who starts with the ghost sounds evasive,
    so this helper checks the apology comes first and the
    lateness is owned outright, before the elevator is
    blamed for a single held door or haunted floor.
    """
    return text.startswith("Sorry I'm late")


def line_stays_single_and_short(text: str) -> bool:
    """Check the excuse stays one short line with no break.

    The bounty wants one line that lands in two seconds,
    so this helper rejects line breaks, requires a final
    full stop, and keeps the whole report short enough
    to be delivered deadpan at an office doorway.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".") and len(stripped) <= 200


def lateness_signature(line: str = ENTRY) -> str:
    """ENTRY の文字数と単語数から短い署名文字列を作る。

    本文の言葉を一切変えずに、形の情報だけを組み合わせることで
    この幽霊エレベーターの言い訳を他の遅刻の言い訳と区別できる
    印を返す独自の実装で、検証の補助として使う。
    """
    total_chars = len(line)
    total_words = len(line.split())
    # 署名は読みやすさのため区切り文字で三要素を連結する
    return f"late::{total_words}words::{total_chars}chars"


def main() -> None:
    parts = elevator_incident_parts(ENTRY)
    assert parts == ["held the doors for a ghost", "origin story", "floor by floor", "wrong one"], parts
    assert excuse_opens_with_apology(ENTRY), "apology must come before the explanation"
    assert line_stays_single_and_short(ENTRY), "one short line only"
    assert lateness_signature().startswith("late::"), lateness_signature()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
