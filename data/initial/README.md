# Two unresolved mid-infrared excesses | 13 December 2026

Draft for discussion with Skydex and Disk Detective. No public submission has been made. These are known catalog sources. Novelty, physical association and disk status remain unverified.

## Review request

Can anyone identify a background galaxy or independent mid-infrared observation at either position? We find repeatable WISE W3 detections near two Gaia stars. Both have roughly stellar near-infrared continua in SPHEREx DR1, while the WISE flux densities rise steeply beyond 5 microns. The most useful checks would be independent W3/W4 point-spread-function fits including neighbours, a search of existing excess catalogs by position and higher-resolution mid-infrared imaging.

| Quantity | Target 0 | Target 1 |
|---|---|---|
| AllWISE | J212319.69−244039.2 | J191837.44+583027.0 |
| Gaia DR3 | 6815442607113409536 | 2143264516944824960 |
| 2MASS | 21231970−2440390 | 19183744+5830271 |
| AllWISE RA, Dec in degrees | 320.8320764, −24.6775695 | 289.6560088, +58.5075027 |
| W3 / W4 in Vega mag | 9.689 ± 0.060 / 7.416 ± 0.149 | 10.498 ± 0.047 / 8.233 ± 0.149 |
| W3 / W4 in mJy | 4.22 / 9.04 | 2.00 / 4.26 |
| Approximate stellar W3 / W4 in mJy | 0.35 / 0.10 | 0.36 / 0.10 |
| W3 / W4 offsets from W1 in arcsec | 0.81 / 0.10 | 0.41 / 0.68 |
| Usable W3 exposures / median mag | 22 / 9.709 | 53 / 10.568 |

## Evidence and caveats

The search started with 342,252 AllWISE entries in ten selected fields. We checked images for 15 of 110 Gaia-filtered candidates. This selected sample cannot establish population rates. WISE, unWISE and individual frames share underlying data. The fitted centres use circular Gaussians and do not have calibrated errors. The nearest other Gaia detection to target 0 lies 16.3 arcsec away. Target 1 had no other match in the 18 arcsec cone. An unresolved contaminant could still explain either signal. WISE W3 and W4 resolutions are about 6.5 and 12 arcsec.

SIMBAD Harvard returned no entry within 10 arcsec of either target on 13 December 2026. Exact designation searches found no clear prior report. Skydex and ELG repository filenames had no obvious match. This was not a full coordinate or alias search. NED and VizieR queries did not yield usable results. Please complete these checks before any novelty claim. No claim of non-natural origin is supported.

## Reproduction

In this folder run python model.py and python plot.py with numpy, astropy and matplotlib. To refresh stamps run python extract.py first (about 642 MB). The two blank channels in each cube produce expected all-NaN warnings. Index 0 and 1 correspond to the table columns above.

The exploratory model fits solar-metallicity Castelli–Kurucz atmospheres to 2MASS JHKs and WISE W1/W2 with free normalization, log g 4 or 4.5 and a simple extinction law. Both fits land at the upper extinction boundary. Temperatures and extinction are not measurements. Fluxes are interpolated in log space at nominal wavelengths without passband integration or colour corrections, so ratios are indicative. The model is independent of W3/W4 and the SPHEREx extraction.

SPHEREx uses the 102-plane DR1 HiPS cube, tiles 12106 and 3807. A radius of 1.5 pixels (about 19 arcsec) and a 3–6 pixel background annulus give a blended, uncorrected aperture spectrum. Two blank channels leave 100 finite samples per field. The central pixels carry the known-source flag in the populated planes. No formal uncertainties or aperture correction applied. The cubes cover 0.75–5 microns only.

Sources include NASA/IPAC IRSA SPHEREx DR1 https://doi.org/10.26131/IRSA679 , AllWISE and WISE All-Sky single-exposure tables, 2MASS PSC, ESA Gaia DR3, unWISE, SIMBAD/CDS and STScI grid https://ssb.stsci.edu/trds/grid/ck04models/ckp00/ . Original query responses and derived measurements are included. The upstream Skydex template is included for reference. This is a review packet, not a validated pull request.
