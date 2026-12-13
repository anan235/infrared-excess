import numpy as np
import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,2,figsize=(11,4.8),sharey=True)
for i,name in enumerate(['J212319.69−244039.2','J191837.44+583027.0']):
 t=np.load('stamp%d.npz'%i)
 y,x=np.indices((15,15))
 r=np.hypot(x-t['x'],y-t['y'])
 a=t['img'];w=t['wave']
 med=np.nanmedian(a[:,(r>3)&(r<6)],axis=1)
 pix=1e9*4*np.pi/(12*16384**2)
 m=(a[:,r<1.5]-med[:,None]).sum(axis=1)*pix
 np.savetxt('spectrum%d.csv'%i,np.c_[w,m],delimiter=',',header='wavelength_um,aperture_mJy',comments='')
 print(name,np.isfinite(m).sum(),[(v,np.nanmedian(m[abs(w-v)<.18])) for v in [1.2,2.2,3.4,4.6]])
 l,_,f,z,_=np.loadtxt('model%d.csv'%i,delimiter=',',skiprows=1).T
 b=ax[i];b.set_title(name);b.loglog(l,z,'--',color='#416685',label='Stellar estimate')
 b.scatter(w,m,s=9,color='#15887a',label='SPHEREx aperture')
 b.scatter(l,f,color='#d5572f',label='2MASS and WISE',zorder=4)
 b.set(ylim=(.055,35),xlabel='Wavelength (μm)',xticks=[1,2,4,8,12,22],xticklabels=['1','2','4','8','12','22']);b.grid(alpha=.18);b.axvspan(5.1,26,color='#fff3e4',zorder=-3)
ax[0].set_ylabel('Flux density (mJy)');ax[0].legend(fontsize=8)
fig.tight_layout(rect=(0,.075,1,1));fig.text(.065,.035,'Shading marks wavelengths beyond SPHEREx. Apertures include nearby light. Only positive fluxes appear on the log scale.',fontsize=9)
fig.savefig('Spectra.png',dpi=150)
