"""Regenerate the vector figure from point_counts.csv with Python and Tectonic."""
import csv
import subprocess
from fractions import Fraction
from math import sqrt
from pathlib import Path
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
with (root/'point_counts.csv').open(encoding='utf8') as f:
    points = [row for row in csv.DictReader(f) if row['genus']=='7']
assert [int(row['points']) for row in points] == list(range(1,8))

tex = [r"""\documentclass[11pt]{article}
\usepackage[paperwidth=468bp,paperheight=184bp,margin=0bp,noheadfoot]{geometry}
\usepackage{xcolor}
\pagestyle{empty}
\begin{document}
\setlength{\parindent}{0pt}
\setlength{\unitlength}{1bp}
\noindent\begin{picture}(468,178)
\put(234,168){\makebox(0,0){\small Mean normalized Frobenius trace}}
\put(234,10){\makebox(0,0){\small Number of rational points}}
"""]
for k in range(3):
    x0,center,step = 19+151*k, 88, 17
    tex.append(r'\put(%d,153){\makebox(0,0){\small Power $%d$}}' % (x0+68,15+k))
    for tick in range(-3,4):
        y = center+step*tick
        tex.append(r'\put(%d,%d){\color[gray]{%s}\rule{136bp}{%sbp}}'
                   % (x0,y,'0.4' if not tick else '0.86','0.55' if not tick else '0.3'))
        if not k:
            tex.append(r'\put(9,%d){\makebox(0,0){\footnotesize $%d$}}' % (y,tick))
    for i,row in enumerate(points):
        v = float(Fraction(row['Y'+str(k+1)]))/sqrt(3**(k+1))
        x = x0+11+19*i
        y = center+step*v
        tex.append(r'\put(%.2f,%.4f){\rule{0.8bp}{%.4fbp}}' % (x-0.4,min(y,center),abs(y-center)))
        tex.append(r'\put(%d,%.4f){\circle*{4}}' % (x,y))
        tex.append(r'\put(%d,26){\makebox(0,0){\footnotesize $%d$}}' % (x,i+1))
tex.append(r'\end{picture}\end{document}')
with TemporaryDirectory() as tmp:
    source = Path(tmp)/'means.tex'
    source.write_text('\n'.join(tex),encoding='utf8')
    subprocess.run(['tectonic','means.tex'],cwd=tmp,check=True)
    (root/'means.pdf').write_bytes((Path(tmp)/'means.pdf').read_bytes())
