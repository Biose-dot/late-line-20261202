import os

# Pemenang turnamen internal (112 karakter, gate 1-140):
# eskalasi kebakaran kecil berantai — roti terbakar, alarm memanggil
# pemadam, lalu pemadam menawarkan tumpangan ke kantor. Twist akhir
# yang tak terduga inilah yang mengalahkan kandidat lain.
TEXT = "My toast caught fire, the smoke alarm called the fire brigade, and the fireman asked if I wanted a lift to work."

def main():
    # Penulisan entry.txt: direktori diambil dari MAKEFUN_OUTPUT_DIR
    # (default "/output"); gate karakter bounty 1-140 — TEXT 112 karakter,
    # jadi lolos tanpa pemotongan.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
