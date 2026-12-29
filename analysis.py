"""Recalculate key results from local course workbooks. Run with Python 3.10+."""
from io import BytesIO
from zipfile import ZipFile
import numpy as np
from openpyxl import load_workbook

def rows(path, sheet):
    book = load_workbook(path, read_only=True, data_only=True)
    data = list(book[sheet].values)[1:]
    book.close()
    return data

def fit(x, y):
    return np.linalg.lstsq(x, y, rcond=None)[0]

def housing(path):
    data = rows(path, 'Model work')
    assert len(data) == 2484
    x = np.array([[1, *r[2:13], *r[15:18]] for r in data], dtype=float)
    y = np.array([r[13:15] for r in data])
    scores = []
    for design in (x[:, [0,10]], x):
        residual = y - design @ fit(design, y)
        scores.append(1 - (residual**2).sum(axis=0)/((y-y.mean(axis=0))**2).sum(axis=0))
    print('R squared (price, days), list price only then full:', scores)
    return scores

import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
plt.rcParams.update({'font.size':11,'text.color':'#163248','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'xtick.color':'#425a70','ytick.color':'#425a70','xtick.major.size':0,'ytick.major.size':0})
blue='#183957';teal='#00796e';orange='#bc4b26'
def start(title):
 f,a=plt.subplots(figsize=(9,3.8));a.set_title(title,loc='left',fontweight='bold',pad=18);a.set_axisbelow(True);return a
def save(n):
 plt.tight_layout();plt.savefig('analysis.png',dpi=145)
b,f=housing('real-estate-regression.xlsx')
a=start('Housing  /  Share of variation explained in 2,484 sold listings')
for i,(k,p) in enumerate(zip(['Days on market · full model','Sale price · full model','Sale price · list price only'],[f[1],f[0],b[0]])):
 a.barh(k,100*p,height=.45,color=[orange,teal,blue][i]);a.text(p*100+1,i,f'{100*p:.2f}%',va='center')
a.set_xlim(0,100);a.grid(axis='x',alpha=.25);a.xaxis.set_major_formatter(StrMethodFormatter('{x:.0f}%'));save('housing')
