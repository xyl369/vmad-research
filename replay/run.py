"""Run the seven dated VMAD programs in isolation. Python 3.12, see README.md."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib, os, shutil, sys, subprocess
import numpy as np
import scipy, sympy, matplotlib
from scipy.special import sph_harm_y

ADAPTER = """from scipy.special import sph_harm_y
def sph_harm(m, degree, azimuth, polar):
    return sph_harm_y(degree, m, polar, azimuth)
"""

def main():
    home = Path(__file__).resolve().parent
    if not __debug__:
        raise SystemExit('Run without -O')
    scope = {}
    exec(ADAPTER,scope)
    az, pol = .731, 1.139
    expected = -np.sqrt(3/(8*np.pi))*np.exp(1j*az)*np.sin(pol)
    np.testing.assert_allclose(scope['sph_harm'](1,1,az,pol),expected,rtol=1e-13)
    np.testing.assert_allclose(scope['sph_harm'](1,2,az,pol),
                               -np.sqrt(15/(8*np.pi))*np.exp(1j*az)*np.sin(pol)*np.cos(pol),rtol=1e-13)
    print("CPython",sys.version.split()[0],"NumPy",np.__version__,"SciPy",scipy.__version__,"SymPy",sympy.__version__,"Matplotlib",matplotlib.__version__)
    print('Spherical-harmonic conventions checked at m=1, degrees 1 and 2.')
    expected_hashes = (home/'stdout.sha256').read_text().splitlines()
    assert len(expected_hashes)==7
    mismatches = []
    with TemporaryDirectory(prefix='vmad-replay-') as td:
        work = Path(td)
        d = work/'verification'
        shutil.copytree(home.parent/'verification',d)
        (work/'assets').mkdir()
        env = dict(os.environ,MPLCONFIGDIR=str(work/'mpl'),MPLBACKEND='Agg')
        for entry in expected_hashes:
            target, name = entry.split()
            path = d/name
            code = path.read_text(encoding='utf-8')
            if 'from scipy.special import sph_harm\n' in code:
                path.write_text(code.replace('from scipy.special import sph_harm\n',ADAPTER),encoding='utf-8')
            run = subprocess.run([sys.executable,'-IB',str(path)],cwd=work,env=env,check=True,stdout=subprocess.PIPE)
            actual = hashlib.sha256(run.stdout).hexdigest()
            print(name,actual,'MATCH' if actual==target else 'DIFF')
            if actual!=target:
                mismatches.append(name)
                print(run.stdout.decode('utf-8',errors='replace'))
    if mismatches:
        raise SystemExit('Inspect stdout differences for '+', '.join(mismatches))
    print('7/7 stdout hashes match the SciPy 1.16.3 reference. Figures not compared.')
if __name__=='__main__':
    main()
