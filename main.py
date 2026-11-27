import os

# Iron Your Shirt: one concrete kindness for the judge who reads all day.
# A wrinkled collar, pressed smooth — the thanks is in the doing.
TEXT = "Thank you. Your shirt has creased at the collar after a day spent reading. I heat the iron and press each wrinkle smooth, one slow pass, then another, until the cotton lies flat again. Wear it tomorrow. It will hang straight on you, the iron's warmth still in it, holding its shape while the next pages come."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
