import tarfile, glob, io, csv, numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import lsq_linear

out = []
for i, prefix in enumerate(["J212", "J191"]):
    pos = [(320.8320764, -24.6775695), (289.6560088, 58.5075027)][i]

    def off(x, y):
        return [(pos[0] - x) * 3600 * np.cos(np.deg2rad(pos[1])), (y - pos[1]) * 3600]

    near = [
        off(float(r["ra"]), float(r["dec"]))
        for r in csv.DictReader(open("wise" + str(i)))
    ]
    near = [d for d in near if 1 < np.linalg.norm(d) < 32]
    if i:
        near += [off(289.65672986, 58.50857935)]
    print(i, near)
    with tarfile.open(glob.glob(prefix + "*.tar.gz")[0]) as t:
        for m in t:
            k = int(m.name.split("-w")[1][0])
            if k < 3:
                continue
            a = fits.open(io.BytesIO(t.extractfile(m).read()))[0]
            y, x = np.indices(a.data.shape)
            ra, dec = WCS(a.header).all_pix2world(x, y, 0)
            X, Y = off(ra, dec)
            good = np.hypot(X, Y) < 29
            X, Y, z = X[good], Y[good], a.data[good]
            for fac in [0.9, 1, 1.1]:
                sig = (3 if k == 3 else 5) * fac

                def solve(src):
                    mat = np.array(
                        [
                            np.exp(-((X - x) ** 2 + (Y - y) ** 2) / (2 * sig**2))
                            for x, y in src
                        ]
                        + [np.ones_like(X), X, Y]
                    ).T
                    r = lsq_linear(
                        mat, z, bounds=([0] * len(src) + [-np.inf] * 3, np.inf)
                    )
                    return r.x[0], np.sum(r.fun**2)

                solo = solve([(0, 0)])
                joint = solve([(0, 0)] + near)
                null = solve(near)
                out.append([i, k, fac, joint[0] / solo[0], 1 - joint[1] / null[1]])
                print(out[-1])
np.savetxt(
    "deblend.csv",
    out,
    delimiter=",",
    header="target,band,width_multiplier,amplitude_vs_solo,residual_power_reduction_vs_neighbors_only",
    comments="",
    fmt="%.5g",
)
