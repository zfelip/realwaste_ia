from pathlib import Path
from IPython.display import display
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score, adjusted_rand_score, normalized_mutual_info_score
from threadpoolctl import threadpool_limits
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT/'data/processed'; FIG = ROOT/'reports/figures'; TAB = ROOT/'reports/tables'
for d in (DATA,FIG,TAB): d.mkdir(parents=True,exist_ok=True)
LIMIT = threadpool_limits(limits=2)
def load():
    a=np.load(DATA/'images.npz'); return a['X'],a['y'],a['files']
def spaces():
    a=np.load(DATA/'pca.npz'); return {'pixels':a['scaled'], 'PCA':a['Z'][:,:50]}
def save(name):
    plt.tight_layout(); plt.savefig(FIG/(name+'.png'),dpi=150,bbox_inches='tight'); plt.show(); plt.close()
def table(df,name):
    df.to_csv(TAB/(name+'.csv'),index=False); display(df)
def scatter(z,y):
    for c in np.unique(y):
        m=y==c; plt.scatter(z[m,0],z[m,1],s=5,alpha=.55,label=c)
    plt.legend(fontsize=7,markerscale=2)
def metrics(x,y,l):
    keep=l!=-1; k=len(np.unique(l[keep])); valid=2<=k<keep.sum()
    return dict(groups=k,noise=int((~keep).sum()),n=len(l),silhouette=silhouette_score(x[keep],l[keep]) if valid else np.nan,DB=davies_bouldin_score(x[keep],l[keep]) if valid else np.nan,CH=calinski_harabasz_score(x[keep],l[keep]) if valid else np.nan,ARI=adjusted_rand_score(y,l),NMI=normalized_mutual_info_score(y,l))
