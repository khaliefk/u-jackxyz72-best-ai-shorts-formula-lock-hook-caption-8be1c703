ENTRY = "H0-2:6:00alarm,wallet$blur:'I slept,AI farmed;1 broke'loop$/what?|Cperword MontXB48mid@72%≤3words,gold$=proof|R30:0alarm,3@2:00claim,9@3:30swap rehooks'then…',15@5:00fail'but…',22$payoff'Beat it tomorrow?'→0|T:Veo3,11LabsAdam.5,CapCut1080x1920,cut/1.5s-14LUFS|keep3locks,new$+fail"


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} outside 1..280"
    assert ENTRY.strip(), "entry must not be only whitespace"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
