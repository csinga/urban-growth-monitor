"""Where did the built-up area expand?."""

from collections import Counter


def analyze(data):
    a,b = data["before"],data["after"]
    h,w = len(a),len(a[0])
    if not w or len(b)!=h or any(len(r)!=w or set(r)-set("01?") for r in a+b):
        raise ValueError("Expected aligned binary rows with ? for unknown")
    if not 0 < data["resolution_m"] <= 10000:
        raise ValueError("Invalid pixel size")
    output, totals = [], Counter()
    for y in range(h):
        row=[]
        for x in range(w):
            pair = a[y][x]+b[y][x]
            if pair == "01":
                neighbors = [a[i][j] for i in range(max(0,y-1),min(h,y+2))
                             for j in range(max(0,x-1),min(w,x+2)) if (i,j)!=(y,x)]
                n = neighbors.count("1")
                code = ("?" if not neighbors or "?" in neighbors else
                        "I" if n>=len(neighbors)/2 else "E" if n else "S")
            else:
                code = {"00":".","10":"L","11":"B"}.get(pair,"?")
            totals[code]+=1
            row.append(code)
        output.append("".join(row))
    area = data["resolution_m"]**2 / 10000
    return dict(change=output,hectares={k:round(v*area,4) for k,v in totals.items()},
                net_classified_gain_ha=round((sum(totals[k] for k in "IES")-totals["L"])*area,4))

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
