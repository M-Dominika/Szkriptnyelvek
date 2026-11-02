INPUT="string1.py"
OUTPUT="string1_clean.py"
def main():
    with open(INPUT, encoding="utf-8") as inp, open(OUTPUT, "w", encoding="utf-8") as out:
        for line in inp:
            if line.find("#")==-1:
                out.write(line)
            else:
                continue

if __name__ == '__main__':
    main()
