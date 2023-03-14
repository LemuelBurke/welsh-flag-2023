import sys, datetime

# Welsh dragon, facing left (towards the flagpole). 4 = dragon
DRAGON = [
"..44..........4..4..4...........",
".4444........444444444..........",
"44.4444.....444444444......44...",
".4..444444444444444444444...4...",
"......4444444444444444444..44...",
".....44.444......444..4444......",
"....44...44.......44..44........",
]
OFFSET = 10
ART = []
for r in range(7):
    row = ["."] * 52 if r < 3 else ["2"] * 52      # top half white, bottom half green
    for c, v in enumerate(DRAGON[r]):
        if v != ".": row[OFFSET + c] = v
    ART.append("".join(row))

COUNTS = {"1": 1, "2": 5, "3": 10, "4": 18}
START = datetime.date(2023, 1, 1)  # 2023 starts on a Sunday

assert all(len(r) == 52 for r in ART)
if sys.argv[1:] == ["preview"]:
    for row in ART:
        print(row.replace(".", " ").replace("2", "░").replace("4", "█"))
    print("total commits:", sum(COUNTS[c] for r in ART for c in r if c != "."))
else:
    for col in range(52):
        for row in range(7):
            c = ART[row][col]
            if c != ".":
                print((START + datetime.timedelta(weeks=col, days=row)).isoformat(), COUNTS[c])
