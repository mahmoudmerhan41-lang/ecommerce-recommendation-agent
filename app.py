"""Explainable product recommendation agent."""
from __future__ import annotations
from dataclasses import dataclass, field

SYNONYMS={"اسود":"black","أبيض":"white","احمر":"red","كبير":"large","صغير":"small"}
@dataclass
class Product:
    name:str; category:str; price:float; rating:float; stock:int; features:list=field(default_factory=list)
@dataclass
class Brief:
    category:str; budget:float; wants:list=field(default_factory=list)

def normalise(words):
    return {SYNONYMS.get(w.lower(),w.lower()) for w in words}

def recommend(catalog,brief:Brief,top=3):
    wants=normalise(brief.wants); scored=[]
    for p in catalog:
        if p.category!=brief.category or p.price>brief.budget or p.stock<=0: continue
        matched=wants & normalise(p.features)
        score=round(0.45*(p.rating/5)+0.4*(len(matched)/max(len(wants),1))+0.15*(1-p.price/brief.budget),3)
        reasons=[f"rated {p.rating}/5",f"${p.price:.0f} within ${brief.budget:.0f} budget"]
        if matched: reasons.append("matches: "+", ".join(sorted(matched)))
        scored.append({"product":p.name,"score":score,"reasons":reasons})
    return sorted(scored,key=lambda x:x["score"],reverse=True)[:top]

CATALOG=[Product("Trail Runner","shoes",85,4.8,12,["black","waterproof","light"]),
         Product("City Walker","shoes",60,4.5,30,["white","light"]),
         Product("Summit Boot","shoes",140,4.9,5,["black","waterproof"]),
         Product("Sold Out Sneaker","shoes",50,5.0,0,["black","waterproof","light"])]
if __name__=="__main__":
    for r in recommend(CATALOG,Brief("shoes",100,["اسود","waterproof"])): print(r)
