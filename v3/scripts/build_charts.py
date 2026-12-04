#!/usr/bin/env python3
"""Usage: python build_charts.py /path/to/Processed.csv --output-dir /path/to/figures
Generates all 11 statistical PNGs at 300 dpi. Refuses existing figure files
unless --overwrite is supplied. SciPy/seaborn are optional runtime helpers.
"""
import argparse,json
from pathlib import Path
import numpy as np,pandas as pd,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
try:
 import seaborn as sns
except ImportError: sns=None
try:
 from scipy.stats import pearsonr
except Exception: pearsonr=None

def main():
 p=argparse.ArgumentParser(); p.add_argument('csv'); p.add_argument('--output-dir',default='figures'); p.add_argument('--overwrite',action='store_true'); args=p.parse_args()
 out=Path(args.output_dir); out.mkdir(parents=True,exist_ok=True); d=pd.read_csv(args.csv)
 numeric=['flood_mean','drought_mean','temp_mean','crop_mean','pop_mean','flood_mean_norm','drought_mean_norm','temp_mean_norm','crop_mean_norm','pop_mean_norm','Hazard','Exposure','Vulnerability','CMRI']
 need=['adm2_name_x','adm1_name_x','Risk_Class']+numeric; missing=[c for c in need if c not in d]
 if missing: raise ValueError('Missing required columns: '+', '.join(missing))
 for c in numeric: d[c]=pd.to_numeric(d[c],errors='raise')
 if not np.isfinite(d[numeric].to_numpy()).all(): raise ValueError('Nonfinite required numerical data')
 if d[['adm2_name_x','adm1_name_x','Risk_Class']].isna().any().any(): raise ValueError('Missing district, province or risk label')
 if d.adm2_name_x.duplicated().any(): raise ValueError('Duplicate district names: use official codes rather than name joins')
 if len(d)!=160: raise ValueError(f'Expected 160 districts, found {len(d)}')
 prov=['Punjab','Khyber Pakhtunkhwa','Sindh','Balochistan','Azad Kashmir','Gilgit Baltistan','Islamabad']
 d['province_label']=d.adm1_name_x.replace({'Gilgit-Baltistan':'Gilgit Baltistan'})
 if set(d.province_label)!=set(prov): raise ValueError('Unexpected/missing provinces: '+str(set(d.province_label)^set(prov)))
 lab=[v.replace('Gilgit Baltistan','Gilgit-Baltistan') for v in prov]; pc=['#4477AA','#CC6677','#6699CC','#DDCC77','#88CCEE','#AA4499','#999999']; cc={'Hazard':'#D98C2B','Exposure':'#4477AA','Vulnerability':'#8E6BA8'}
 plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif'],'font.size':10,'savefig.dpi':300,'axes.spines.top':False,'axes.spines.right':False})
 def save(name,fig):
  path=out/name
  if path.exists() and not args.overwrite: raise FileExistsError(f'{path}: choose a new output directory or --overwrite')
  fig.savefig(path,dpi=300,bbox_inches='tight',facecolor='white'); plt.close(fig)
 top=d.sort_values('CMRI',ascending=False,kind='stable').head(15).copy(); bottom=d.sort_values('CMRI',ascending=True,kind='stable').head(15).copy(); y=np.arange(15); names=top.adm2_name_x.tolist(); x=np.arange(7); mean=d.CMRI.mean(); median=d.CMRI.median()
 f,a=plt.subplots(figsize=(8,5.6)); a.hist(d.CMRI,bins=20,color='#7A9E9F',edgecolor='white'); a.axvline(mean,color='red',ls='--',label=f'Mean = {mean:.3f}'); a.axvline(median,color='blue',ls='--',label=f'Median = {median:.3f}'); a.set(xlabel='CMRI score',ylabel='Number of districts',title='Distribution of District CMRI Scores'); a.legend(); f.tight_layout(); save('Figure_1.png',f)
 order=['Very Low','Low','Moderate','High','Very High']; counts=d.Risk_Class.value_counts().reindex(order,fill_value=0)
 if not set(d.Risk_Class).issubset(set(order)): raise ValueError('Unexpected Risk_Class labels')
 f,a=plt.subplots(figsize=(8,5.6)); b=a.bar(order,counts,color=plt.get_cmap('YlOrRd')(np.linspace(.15,.9,5)),edgecolor='#555'); a.bar_label(b,padding=3); a.set(xlabel='Risk class',ylabel='Number of districts',title='District Counts by Climate Migration Risk Class',ylim=(0,max(counts)*1.16)); f.tight_layout(); save('Figure_2.png',f)
 pr=d.groupby('province_label').CMRI.agg(['mean','std','count']).reindex(prov); f,a=plt.subplots(figsize=(9,5.8)); a.bar(x,pr['mean'],yerr=pr['std'].fillna(0),capsize=4,color=pc); a.axhline(mean,color='red',ls='--',label=f'National mean = {mean:.3f}'); a.set_xticks(x,lab,rotation=32,ha='right'); a.set(xlabel='Province',ylabel='Mean CMRI (± 1 SD)',title='Provincial Mean CMRI with Standard Deviation'); a.legend(frameon=False); a.text(.01,.02,'Islamabad: n = 1; SD not defined.',transform=a.transAxes,fontsize=8); f.tight_layout(); save('Figure_3.png',f)
 f,a=plt.subplots(figsize=(9,5.8)); bp=a.boxplot([d.loc[d.province_label==v,'CMRI'].values for v in prov],patch_artist=True,showfliers=True,flierprops={'marker':'o','markersize':3,'markerfacecolor':'white','markeredgecolor':'#333'})
 for b,col in zip(bp['boxes'],pc): b.set_facecolor(col)
 a.axhline(mean,color='red',ls='--',label=f'National mean = {mean:.3f}'); a.set_xticks(np.arange(1,8),lab,rotation=45,ha='right'); a.set(xlabel='Province',ylabel='CMRI score',title='District CMRI Distributions by Province'); a.legend(frameon=False); f.tight_layout(); save('Figure_4.png',f)
 m=d.groupby('province_label')[list(cc)].mean().reindex(prov); f,a=plt.subplots(figsize=(9,5.8)); w=.24
 for j,c in enumerate(cc): a.bar(x+(j-1)*w,m[c],w,label=c,color=cc[c])
 a.set_xticks(x,lab,rotation=32,ha='right')
 for tick,col in zip(a.get_xticklabels(),pc): tick.set_color(col)
 a.set(xlabel='Province',ylabel='Mean normalized component score (0–1)',title='Mean CMRI Component Scores by Province',ylim=(0,1)); a.legend(loc='upper right',frameon=False); f.tight_layout(); save('Figure_6_Component_Contributions_Province.png',f)
 f,a=plt.subplots(figsize=(9,7.2)); left=np.zeros(15)
 for c in cc: a.barh(y,top[c],left=left,color=cc[c],label=c,height=.72); left+=top[c].to_numpy()
 a.set_yticks(y,names); a.invert_yaxis(); a.set(xlabel='Component score (sum = 3 × CMRI)',ylabel='District',title='Top 15 Districts by CMRI: Component Contributions'); a.legend(loc='upper right',bbox_to_anchor=(1,1.12),ncol=3,frameon=False,fontsize=8); f.tight_layout(); save('Figure_10_Top15_Components_Stacked.png',f)
 f,a=plt.subplots(figsize=(9,7.2))
 for j,(c,l,col) in enumerate([('flood_mean_norm','Flood','#E69F00'),('drought_mean_norm','Drought','#D55E00'),('temp_mean_norm','Temperature','#4477AA')]): a.barh(y+(j-1)*.23,top[c],height=.23,label=l,color=col)
 a.set_yticks(y,names); a.invert_yaxis(); a.set(xlabel='Normalized sub-indicator score (0–1)',ylabel='District',title='Hazard Subcomponents in the Top 15 Districts',xlim=(0,1)); a.legend(loc='upper right',bbox_to_anchor=(1,1.12),ncol=3,frameon=False,fontsize=8); f.tight_layout(); save('Figure_11_Hazard_Subcomponents_Top15.png',f)
 f,a=plt.subplots(figsize=(9,7.2))
 for j,(c,l,col) in enumerate([('crop_mean_norm','Cropland','#88CC66'),('pop_mean_norm','Population density','#117733')]): a.barh(y+(j-.5)*.28,top[c],height=.28,label=l,color=col)
 a.set_yticks(y,names); a.invert_yaxis(); a.set(xlabel='Normalized sub-indicator score (0–1)',ylabel='District',title='Exposure Subcomponents in the Top 15 Districts',xlim=(0,1)); a.legend(loc='upper right',bbox_to_anchor=(1,1.12),ncol=2,frameon=False,fontsize=8); f.tight_layout(); save('Figure_12_Exposure_Subcomponents_Top15.png',f)
 f,a=plt.subplots(figsize=(9,6.5)); f.subplots_adjust(right=.64,bottom=.15,top=.88); sc=a.scatter(d.Hazard,d.Vulnerability,c=d.CMRI,cmap='viridis',vmin=0,vmax=1,s=30,edgecolor='white',linewidth=.3)
 for j,(_,r) in enumerate(top.sort_values('Vulnerability',ascending=False,kind='stable').iterrows()): a.annotate(r.adm2_name_x,xy=(r.Hazard,r.Vulnerability),xytext=(1.05,.95-j*.055),textcoords='axes fraction',fontsize=8,va='center',arrowprops={'arrowstyle':'-','lw':.5,'color':'#999'},annotation_clip=False)
 a.axvline(.5,color='#777',ls='--'); a.axhline(.5,color='#777',ls='--'); a.set(xlabel='Hazard component score (0–1)',ylabel='Vulnerability component score (0–1)',title='Hazard vs Vulnerability (Color = CMRI)',xlim=(0,1),ylim=(0,1)); ca=f.add_axes([.94,.2,.018,.55]); f.colorbar(sc,cax=ca,label='CMRI Score'); save('Figure_13_Scatter_Hazard_vs_Vuln.png',f)
 cols=['Hazard','Exposure','Vulnerability','CMRI','flood_mean_norm','drought_mean_norm','temp_mean_norm','crop_mean_norm','pop_mean_norm']; labels=['Hazard','Exposure','Vulnerability','CMRI','Flood','Drought','Temperature','Cropland','Population density']; cor=d[cols].corr(method='pearson')
 f,a=plt.subplots(figsize=(8.6,7.6)); im=a.imshow(cor,vmin=-1,vmax=1,cmap='coolwarm'); a.set_xticks(np.arange(9),labels,rotation=45,ha='right'); a.set_yticks(np.arange(9),labels)
 for i in range(9):
  for j in range(9): a.text(j,i,f'{cor.iloc[i,j]:.2f}',ha='center',va='center',fontsize=8,color='white' if abs(cor.iloc[i,j])>.8 else 'black')
 a.set_title('Pearson Correlations among CMRI Components and Indicators'); f.colorbar(im,ax=a,pad=.02,label='Pearson correlation (r)'); f.tight_layout(); save('Figure_14_Correlation_Heatmap.png',f)
 f,axs=plt.subplots(1,3,figsize=(9,4.6),sharey=True)
 for a,c in zip(axs,cc):
  a.scatter(d[c],d.CMRI,s=23,color=cc[c],alpha=.75,edgecolor='white',linewidth=.25); fit=np.polyfit(d[c],d.CMRI,1); xx=np.linspace(d[c].min(),d[c].max(),100); a.plot(xx,np.polyval(fit,xx),color='#666',ls='--',lw=1.5); r=float(d[c].corr(d.CMRI)); a.text(.05,.93,f'Pearson r = {r:.2f}',transform=a.transAxes,va='top',fontsize=9); a.set_title(c); a.set_xlabel(c+' score (0–1)'); a.set_ylim(0,1); a.grid(alpha=.18)
 axs[0].set_ylabel('CMRI score'); f.suptitle('CMRI vs. Components',y=1.02); f.tight_layout(); save('Figure_15_CMRI_vs_Components.png',f)
 audit={'rows':len(d),'mean':float(mean),'median':float(median),'top15':names,'bottom15':bottom.adm2_name_x.tolist(),'correlations':cor.to_dict(),'component_sum_max_abs_error':float(np.abs(d[list(cc)].sum(axis=1)-3*d.CMRI).max())}
 audit_path=out/'Chart_audit.json'
 if audit_path.exists() and not args.overwrite: raise FileExistsError(str(audit_path))
 audit_path.write_text(json.dumps(audit,indent=2),encoding='utf-8'); print(json.dumps(audit,indent=2))
if __name__=='__main__': main()
