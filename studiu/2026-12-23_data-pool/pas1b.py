import pyarrow.parquet as pq, numpy as np, scipy.sparse as sp, re, time, pickle, unicodedata
from sklearn.feature_extraction.text import CountVectorizer
t=time.time(); titles=[]; docs=[]
for f in ('data/w0.parquet','data/w1.parquet'):
    pf=pq.ParquetFile(f)
    for b in pf.iter_batches(batch_size=20000, columns=['title','text']):
        for ti,tx in zip(b.column('title').to_pylist(), b.column('text').to_pylist()):
            if len(tx)<120: continue
            titles.append(ti); docs.append(ti+'. '+ti+'. '+ti+'. '+tx[:600])
print('articole',len(titles),round(time.time()-t),'s',flush=True)
cv=CountVectorizer(lowercase=True, strip_accents='unicode', token_pattern=r'\b[a-z0-9]{1,6}', min_df=2, dtype=np.float32)
X=cv.fit_transform(docs).tocsr(); print('matrice',X.shape,X.nnz,round(time.time()-t),'s',flush=True)
sp.save_npz('data/X3.npz',X); pickle.dump((titles,cv.vocabulary_),open('data/meta3.pkl','wb')); pickle.dump(docs,open('data/docs3.pkl','wb'))
print('gata',round(time.time()-t),'s')
