"""One-parameter check on outputs of experiment.py. Standard library only.
H and T are frozen approximations from the independent theta autocorrelation.
"""
from pathlib import Path
from math import log,exp
import sys
H=[188.24845746093908,431.22180247565035,614.9972276937473]
T=[12557.437886344573,49476775.82452828,8123581443.401584]
if __name__=='__main__':
    files=sys.argv[1:] or ['strict415.txt','run392.txt','heldout230.txt']
    print('c N R1 R2 R3 prediction_R3 relative_error_R2 relative_error_R3 residual3/abs_integral3')
    for f in files:
        text=(Path(__file__).resolve().parent/f).read_bytes()
        lines=text.decode('utf-16' if text[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8-sig').splitlines()
        for line in lines:
            v=line.split()
            if not v or not v[0].isdigit():continue
            assert len(v)==24
            R=[float(v[i]) for i in (6,12,18)]
            a=log(T[0]/R[0])/H[0]
            y=[t*exp(-a*h) for t,h in zip(T,H)]
            print(*v[:2], *[f'{x:.9g}' for x in [*R,y[2],y[1]/R[1]-1,y[2]/R[2]-1,float(v[23])/abs(float(v[22]))]])
