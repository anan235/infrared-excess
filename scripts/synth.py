import numpy as np, glob, csv
from astropy.io import fits
from astropy.io.votable import parse_single_table


def row(f):
    return next(csv.DictReader(open(f)))


v = fits.getdata("vega.fits")
bands = "Gbp G Grp J H Ks W1 W2 W3 W4".split()
av = np.arange(0, 1.51, 0.05)
# approximate extinction coefficients per band
ext = np.array([1.08, 0.84, 0.63, 0.282, 0.175, 0.112, 0.06, 0.05, 0.03, 0.02])


def filters(b):
    t = parse_single_table(b + ".xml").array
    x, w = [np.asarray(t[k], float) for k in t.dtype.names[:2]]
    w = w * np.gradient(x) * (1 if b.startswith("W") else x)
    return x, w / (w @ np.interp(x, v["WAVELENGTH"], v["FLUX"]))


f = list(map(filters, bands))
grid = []
for file in sorted(glob.glob("[4567]*fits")):
    a = fits.getdata(file)
    for g in ["g35", "g40", "g45", "g50"]:
        x = a["WAVELENGTH"].astype(float)
        mag = -2.5 * np.log10(
            [
                w
                @ np.exp(
                    np.interp(
                        np.log(z), np.log(x), np.log(a[g].astype(float).clip(1e-80))
                    )
                )
                for z, w in f
            ]
        )
        for e in av:
            grid.append([int(file[:4]), int(g[1:]) / 10, e, *(mag + e * ext)])
grid = np.array(grid)
for i in "01":
    r, p, b = [row(n + i) for n in ["gaia", "fp_psc", "allwise_p3as_psd"]]
    obs = np.array(
        [float(r["phot_" + j + "_mean_mag"]) for j in ["bp", "g", "rp"]]
        + [float(p[j + "_m"]) for j in "jhk"]
        + [float(b["w%dmpro" % k]) for k in range(1, 5)]
    )
    print(obs)
    for n in (6, 8):
        diff = obs - grid[:, 3:]
        diff -= diff[:, :n].mean(1)[:, None]
        rms = np.mean(diff[:, :n] ** 2, axis=1) ** 0.5
        j = rms.argmin()
        ratio = 10 ** (-0.4 * diff[:, -2:])
        print(
            i,
            n,
            grid[j, :3],
            rms[j],
            ratio[j],
            np.percentile(ratio[rms < rms[j] + 0.03], [0, 100], axis=0),
        )
        np.savetxt(
            "fit" + i + str(n) + ".csv",
            np.c_[grid[:, :3], rms, ratio],
            delimiter=",",
            header="temperature,logg,Av,rms_mag,W3_factor,W4_factor",
            comments="",
            fmt="%.6g",
        )
