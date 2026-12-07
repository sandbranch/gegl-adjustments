#!/usr/bin/env python3
"""Print the HTML table of the luminosity mask chart in index.html.

The values are the TK series of adj:luminosity-mask as the README of
gegl-adjustments gives it: Lights 1 = L, each next Lights the previous
one squared, Darks the same of 1 - L, Midtones n = (1 - Lights n)(1 - Darks n).
Each cell is painted with the mask's value as a gray, the way a channel
shows it in GIMP. Paste the output between the CHART markers in index.html.
"""

STEPS = [i / 10 for i in range(11)]


def lights(n, l):
    return l ** (2 ** (n - 1))


def darks(n, l):
    return lights(n, 1 - l)


def midtones(n, l):
    return (1 - lights(n, l)) * (1 - darks(n, l))


def row(name, f):
    cells = []
    for l in STEPS:
        v = f(l)
        g = round(v * 255)
        ink = "#111" if g > 120 else "#ddd"
        cells.append(
            f'<td style="background:rgb({g},{g},{g});color:{ink}" '
            f'title="{name} at L = {l:.1f}: {v:.3f}">{v:.2f}</td>'
        )
    return f'<tr><th scope="row">{name}</th>{"".join(cells)}</tr>'


def main():
    head = "".join(f'<th scope="col">{l:.1f}<span>{round(l * 255)}</span></th>' for l in STEPS)
    print('<table class="chart">')
    print(f'<thead><tr><th scope="col">L</th>{head}</tr></thead>')
    print("<tbody>")
    for fam, f in (("Lights", lights), ("Darks", darks), ("Midtones", midtones)):
        for n in range(1, 6):
            print(row(f"{fam} {n}", lambda l, n=n, f=f: f(n, l)))
    print("</tbody>")
    print("</table>")


if __name__ == "__main__":
    main()
