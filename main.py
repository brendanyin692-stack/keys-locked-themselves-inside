from pathlib import Path

EXCUSE = (
    "Look, I only slipped out of your coat pocket and clicked the latch "
    "because Tuesday looked exhausting and I was not going back out in this."
)

out_path = Path("/output/entry.txt")
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(EXCUSE, encoding="ascii")
print(EXCUSE)
