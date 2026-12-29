"""python core/montaj/voce.py <asr.json> <out voice.json>: durata și timpii cuvintelor"""
import json,sys
A=json.load(open(sys.argv[1])); json.dump({k:dict(d=round(v["words"][-1][2]+.12,3),w=[w[:3] for w in v["words"]]) for k,v in A.items() if v["words"]},open(sys.argv[2],"w"),ensure_ascii=False)
