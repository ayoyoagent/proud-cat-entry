import os

# The Plant Fell. I Am At Peace.
# An orange tabby sits upright like a statue in a warm kitchen, chest
# out, chin high, eyes closed in serene satisfaction, one paw still
# raised -- beside an overturned terracotta flowerpot, soil spilled
# in an arc across the floor, one flower lying flat. Wordless.
HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "entry.png")
OUT = "/output/entry.png"
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    """Write the proud-cat picture to /output/entry.png.

    Validates the bundled asset against the gate before writing, so a
    truncated or wrong-sized asset fails loudly here instead of
    scoring Valid 0 on the server. Gate: whole PNG, at most 1 MiB,
    exactly 1024x1024. The bundled asset is a quantized 1024x1024 PNG
    (530,023 bytes) with no text in it.
    """
    with open(ASSET, "rb") as f:
        data = f.read()
    assert 0 < len(data) <= MAX_BYTES, len(data)
    assert data[:8] == PNG_SIGNATURE, "asset is not a PNG"
    assert data[-8:-4] == b"IEND", "asset PNG is truncated"
    # IHDR width/height: gate is exactly 1024x1024.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert (width, height) == (1024, 1024), (width, height)
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
