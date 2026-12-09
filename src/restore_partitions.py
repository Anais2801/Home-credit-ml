"""Recreate only the original deterministic split on a fresh checkout."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from src.step3_models import sha256_file,write_json
from src.step4_final import digest


def restore_partitions(root):
    root=Path(root)
    protocol=json.loads((root/'results/final/protocol.json').read_text())
    path=root/'data/raw/application_train.csv'
    if sha256_file(path)!=protocol['source_sha256']:
        raise ValueError('Raw source differs from the original application table')
    # TARGET is read only to reproduce the original stratification, not to tune.
    frame=pd.read_csv(path,usecols=['SK_ID_CURR','TARGET'])
    if not frame.SK_ID_CURR.is_unique or len(frame)!=307511:
        raise ValueError('Unexpected source IDs or size')
    dev,test=train_test_split(np.arange(len(frame)),test_size=.2,stratify=frame.TARGET,random_state=42)
    split=root/'data/splits';split.mkdir(parents=True,exist_ok=True)
    for tag,indices,filename in [('development',dev,'development_ids.csv'),('final_test',test,'final_test_ids.csv')]:
        ids=frame.iloc[indices][['SK_ID_CURR']].reset_index(drop=True)
        if digest(ids.SK_ID_CURR.astype(int).tolist())!=protocol[tag+'_ids_digest']:
            raise ValueError('Recreated partition does not match the frozen original IDs')
        target=split/filename
        if target.exists() and not pd.read_csv(target).equals(ids):
            raise ValueError('Existing IDs differ; refusing to overwrite')
        ids.to_csv(target,index=False)
    manifest={'source_file':path.name,'sha256':protocol['source_sha256'],'rows':len(frame),'seed':42,'test_fraction':.2}
    target=split/'manifest.json'
    if target.exists() and json.loads(target.read_text())!=manifest:
        raise ValueError('Existing manifest differs')
    write_json(target,manifest)
    print('Original partition IDs verified/restored. No model fitted; no held-out metrics calculated.')


if __name__=='__main__':
    restore_partitions(Path(__file__).resolve().parents[1])
