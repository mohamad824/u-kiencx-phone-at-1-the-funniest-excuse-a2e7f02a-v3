import os

ENTRY = "Resigning: screen-time report 4000 min, flashlight burning in your pocket since Tuesday, 5G lost in basement. Clocking out."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
