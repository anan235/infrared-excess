# Input guide

Suffix 0 denotes J212319 and 1 denotes J191837. Numeric Gaia IDs must be read as strings. All coordinates in METHODS.md are ICRS degrees.

- gaia0 and gaia1 are Gaia DR4 catalogue extracts from https://gea.esac.esa.int/archive/ . The Gaia DR3 filter curves approximate DR4 bands.
- fp_psc and allwise_p3as_psd files contain the 2MASS and AllWISE photometry. The wise files list field sources. Data from NASA/IPAC IRSA at https://irsa.ipac.caltech.edu/ .
- The two compressed FITS archives are from https://unwise.me/ . The optical comparison uses https://www.legacysurvey.org/ . unWISE and AllWISE share exposures.
- The XML profiles come from https://svo2.cab.inta-csic.es/theory/fps/ . Temperature files are solar-metallicity Castelli–Kurucz models at https://ssb.stsci.edu/trds/grid/ck04models/ckp00/ . The reference is CALSPEC alpha_lyr_stis_011 from https://ssb.stsci.edu/trds/calspec/ .
- ps, nedtap, harv, simbib and viz are responses from MAST Pan-STARRS DR2, NASA/IPAC NED, SIMBAD and VizieR. See https://mast.stsci.edu/ , https://ned.ipac.caltech.edu/ and https://cds.unistra.fr/ .
- data/initial preserves the preliminary SPHEREx extraction and earlier monochromatic model for comparison. Use the updated band-integrated results for review. SPHEREx DR1 cube DOI https://doi.org/10.26131/IRSA679 . It does not cover W3 or W4.

Survey and model data retain their original attribution and usage terms. No blanket redistribution license is asserted.
