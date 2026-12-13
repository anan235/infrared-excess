# Review request · 13 December 2026

## Can an unresolved background source explain these two WISE excesses?

We seek independent image fits and cross-identifications for two already catalogued sources. Please check for a coincident red galaxy, cirrus or an earlier disk classification. We would particularly value an empirical WISE point response fit, independent of our Gaussian approximation. This note supersedes the preliminary screening in data/initial/README.md. No physical association or discovery priority is claimed.

| AllWISE | J212319.69−244039.2 (0) | J191837.44+583027.0 (1) |
|---|---:|---:|
| Gaia source | 6815442607113409536 | 2143264516944824960 |
| ICRS degrees | 320.8320764, −24.6775695 | 289.6560088, +58.5075027 |
| W3 / W4 SNR | 18.2 / 7.3 | 23.3 / 7.3 |
| Observed / predicted W3 | 12.47 | 5.61 |
| Observed / predicted W4 | 100.53 | 44.72 |
| W3 / W4 after including W1 and W2 in stellar fit | 11.18 / 89.36 | 5.06 / 40.08 |
| W3 / W4 amplitude relative to isolated fit | 1.010 / 1.022 | 0.927 / 1.005 |

## What changed

NED lists both target positions without a physical type. NED also lists WISEA J212318.97−244026.6 as a galaxy 16.0 arcsec from target 0. Pan-STARRS DR2 records a possible neighbour 4.1 arcsec from target 1 with two detections and only a z-band mean PSF magnitude. Its reality and infrared flux are uncertain. We included both neighbours. The image fits retain a source near each target, though a coincident contaminant would also survive.

SIMBAD cone responses at 10 and 60 arcseconds were empty. Exact identifier searches covering Gaia, 2MASS, WISE and PS1 names found no clear prior excess report. These checks cannot exclude unindexed tables, aliases or other publications. VizieR 12 arcsec searches identify TIC 302376036 and TIC 243317118 respectively as stars. The returned table titles did not identify a debris disk or infrared excess report. A coordinate cross-match to published excess catalogs remains outstanding. Do not claim novelty.

## Offline reproduction

Run python verify.py from the repository root with NumPy 2, SciPy and Astropy. Source 0 and 1 follow the table order. data/initial/ contains the older analysis, including SPHEREx stamps, which only cover wavelengths below 5 microns.

synth.py integrates solar metallicity Castelli–Kurucz spectra against SVO profiles with CALSPEC Vega as reference. The optical bands use Gaia DR4 photometry with Gaia DR3 response curves as proxies. The stellar grid spans 4500–7750 K, log g 3.5–5, and approximate band extinction from Av 0–1.5 mag. Fit files ending in 6 use Gaia BP/G/RP and 2MASS J/H/Ks, while 8 adds W1/W2. We fit a common magnitude offset and minimize unweighted RMS. No W3 or W4 point enters the fits. The eight-band fit for target 1 hits the Av ceiling. The results are sensitivity checks, not precision temperatures, reddening estimates or statistical confidence intervals. Factor estimates refer to catalog flux before image adjustments.

blend.py fits nonnegative circular Gaussians with fixed catalogue centres and a planar background in a 29 arcsecond radius on unWISE data. It includes AllWISE neighbours within 32 arcseconds and the PS1 candidate for target 1. Widths are 3 and 5 arcseconds sigma with ±10% tests. The output compares peak amplitudes to isolated fits and residual power to neighbour-only fits. Neither metric is a calibrated deblended flux or detection probability. The WISE exposures and unWISE images are not independent.

Data sources include NASA/IPAC NED TAP objdir, IRSA AllWISE and 2MASS, ESA Gaia/DPAC, MAST Pan-STARRS DR2, SIMBAD/CDS, unWISE, SVO Filter Profile Service, STScI CALSPEC alpha_lyr_stis_011 and the STScI ck04models/ckp00 grid. Archive rows, photometric filters and model files are included. Nothing has been submitted.
