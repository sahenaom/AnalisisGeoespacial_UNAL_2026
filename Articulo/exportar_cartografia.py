# Ejecutar con %run -i ../Articulo/exportar_cartografia.py desde el notebook 12
# después de A–F y H; no vuelve a muestrear BYM2.
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.api as sm
from statsmodels.discrete.discrete_model import NegativeBinomial
out=ROOT/'Articulo'/'Figuras'; out.mkdir(parents=True,exist_ok=True)
geo=z.copy(); xx=sm.add_constant(design(geo),has_constant='add'); yy=geo.Y.to_numpy(); off=np.log(geo.km2.to_numpy())
for name in ['Poisson','NB2']:
    fit=sm.GLM(yy,xx,family=sm.families.Poisson(),offset=off).fit() if name=='Poisson' else NegativeBinomial(yy,xx,offset=off,loglike_method='nb2').fit(disp=False,maxiter=500)
    mu=np.asarray(fit.predict()); alpha=0 if name=='Poisson' else float(fit.params['alpha']); geo['res_'+name]=(yy-mu)/np.sqrt(mu+alpha*mu**2)
geo['isla']=A.sum(1)==0
geo['sintesis']=np.where((geo.intensidad>=geo.intensidad.quantile(.75)) & (geo.lisa=='HH'),'Coincidencia alta + HH',np.where(geo.intensidad>=geo.intensidad.quantile(.75),'Intensidad alta sin HH','Otros'))
def mapa(col,title,cmap='viridis',categorical=False):
    fig,ax=plt.subplots(figsize=(7,8)); geo.plot(column=col,ax=ax,cmap=cmap,legend=True,categorical=categorical,linewidth=.15,edgecolor='white'); ax.set_title(title); ax.set_aspect('equal'); ax.set_axis_off(); ax.annotate('N ↑',xy=(.94,.96),xycoords='axes fraction'); xmin,xmax=ax.get_xlim(); ymin,ymax=ax.get_ylim(); x=xmin+.07*(xmax-xmin); y=ymin+.05*(ymax-ymin); ax.plot([x,x+1000],[y,y],color='black',lw=2); ax.text(x+500,y,'1 km',ha='center',va='bottom'); fig.savefig(out/(col+'.pdf'),bbox_inches='tight'); plt.close(fig)
for col,title in [('dens_poblacion','Habitantes censales/km²'),('dens_equipamientos','Equipamientos/km²'),('dens_unidades_economicas','Unidades económicas/km²'),('Y','Conteo registrado'),('intensidad','Registros/km²')]: mapa(col,title)
mapa('lisa','Moran local: clasificación FDR','tab10',True)
mapa('sintesis','Coincidencia de intensidad alta y HH','Set2',True)
for col in ['res_Poisson','res_NB2']: mapa(col,'Residuo de Pearson: '+col[4:],'coolwarm')
fig,ax=plt.subplots(figsize=(6,5)); vv=(geo.intensidad-geo.intensidad.mean()).to_numpy()/geo.intensidad.std(ddof=0); ll=weights(A)@vv; ax.scatter(vv[~geo.isla],ll[~geo.isla],s=12,alpha=.6); ax.scatter(vv[geo.isla],ll[geo.isla],s=15,marker='x',label='Sin vecinos'); ax.axhline(0,color='gray'); ax.axvline(0,color='gray'); slope=(vv@ll)/(vv@vv); xx=np.array(ax.get_xlim()); ax.plot(xx,slope*xx,color='black',label='Pendiente = %.3f'%slope); ax.set(xlabel='Intensidad estandarizada',ylabel='Rezago espacial'); ax.legend(); fig.savefig(out/'moran_scatter.pdf',bbox_inches='tight'); plt.close(fig)
fig,ax=plt.subplots(figsize=(7,8)); geo.boundary.plot(ax=ax,color='gray',linewidth=.25); pts.plot(ax=ax,markersize=.4,color='#a54b35',alpha=.35); ax.set_axis_off(); ax.set_title('Eventos registrados en el núcleo urbano'); fig.savefig(out/'puntos.pdf',bbox_inches='tight'); plt.close(fig)
geo.to_file(ROOT/'Articulo'/'cartografia_resultados.gpkg',layer='unidades',driver='GPKG'); geo.drop(columns='geometry').to_csv(ROOT/'Articulo'/'Tablas'/'base_cartografica.csv',index=False); print(geo.lisa.value_counts()); print(geo.sintesis.value_counts()); print('Exportación terminada:',out)
