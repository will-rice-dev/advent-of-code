import sys

def main():
    freqs = {}
    with open(sys.argv[1], "r") as f:
        for line in f:
            cur = line.strip()
            if cur in freqs:
                freqs[cur] += 1
            else:
                freqs[cur] = 1
    part = True if sys.argv[2] == 1 else False
    sorted_freqs = sorted(freqs.items(), key=lambda x: x[1], reverse=part)
    top = 3
    out = 1
    while top > 0 and sorted_freqs:
        item, count = sorted_freqs.pop(0)
        print(f"{item}: {count}")
        out *= int(item)
        top -= 1

    print("Multiplied together: ", out)
    
# Arguments: input file, part (1 or 2)
if __name__ == "__main__":
    main()