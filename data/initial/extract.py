import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
import re,urllib.request,os
for i,(ra,dec) in enumerate([(320.8320764,-24.6775695),(289.6560088,58.5075027)]):
 f='cube'+str(i)
 if not os.path.isfile(f):urllib.request.urlretrieve(re.search(r'https://[^<]+cube.fits',open('ssa'+str(i)).read())[0],f)
 hd=fits.open(f)
 w=WCS(hd[1].header,hd).celestial
 x,y=w.all_world2pix([[ra,dec]],0)[0]
 X,Y=np.rint([x,y]).astype(int)
 img=hd[1].data[:,Y-7:Y+8,X-7:X+8]
 wave=hd['WCS-WAVE'].data['WAVELENGTHS'].ravel()
 print(wave.shape,wave[:4],x,y)
 np.savez_compressed('stamp%d.npz'%i,flags=hd[3].data[:,Y-7:Y+8,X-7:X+8],wave=wave,img=img,x=x-X+7,y=y-Y+7)
