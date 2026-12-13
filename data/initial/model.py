import numpy as np, csv
from pathlib import Path
from astropy.io import fits
lam=np.array([1.235,1.662,2.159,3.353,4.603,11.56,22.09])
zp=np.array([1594,1024,666.7,309.54,171.787,31.674,8.363])
for i in range(2):
 row=lambda n:next(csv.DictReader(open(n+str(i))))
 a,b=row('fp_psc'),row('allwise_p3as_psd')
 mag=np.array([float(a[j+'_m']) for j in 'jhk']+[float(b['w%dmpro'%k]) for k in range(1,5)])
 flux=1e3*zp*10**(-.4*mag)
 fitsgrid=[]
 for temp in range(4500,6250,250):
  t=fits.getdata(str(temp)+'.fits')
  x=t['WAVELENGTH'].astype(float)/10000
  for logg in ['g40','g45']:
   y=t[logg]*x*x
   base=np.exp(np.interp(np.log(lam),np.log(x),np.log(y.clip(1e-90))))
   for av in np.arange(0,.61,.05):
    z=base*10**(-.4*av*np.array([.282,.175,.112,.06,.05,.03,.02]))
    z*=np.exp(np.mean(np.log(flux[:5]/z[:5])))
    fitsgrid.append((np.std(np.log(flux[:5]/z[:5])),temp,logg,av,z))
 score,temp,g,av,z=min(fitsgrid,key=lambda k:k[0])
 print(i,temp,g,av,score,flux,z,flux/z)
 np.savetxt('model%d.csv'%i,np.c_[lam,mag,flux,z,flux/z],delimiter=',',header='micron,Vega_mag,mJy,model_mJy,ratio',comments='')
