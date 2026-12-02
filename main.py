#!/usr/bin/env python3
"""Create a reproducible classroom seating plan from a CSV roster."""
import argparse,csv,random

def assign(students,rows,cols,seed=0):
    if rows<1 or cols<1: raise ValueError("rows and columns must be positive")
    if len(students)>rows*cols: raise ValueError("not enough seats")
    names=[s["name"].strip() for s in students]
    if any(not n for n in names) or len(set(names))!=len(names): raise ValueError("names must be non-empty and unique")
    rng=random.Random(seed)
    counts={}
    for s in students: counts[s.get("group","").strip()]=counts.get(s.get("group","").strip(),0)+1
    ordered=sorted(students,key=lambda s:(-counts[s.get("group","").strip()],rng.random()))
    grid=[[None for _ in range(cols)] for _ in range(rows)]
    def conflicts(r,c,group):
        total=0
        for rr,cc in ((r-1,c),(r,c-1)):
            if rr>=0 and cc>=0 and grid[rr][cc] and grid[rr][cc]["group"]==group: total+=1
        return total
    for student in ordered:
        options=[(conflicts(r,c,student.get("group","").strip()),rng.random(),r,c)
                 for r in range(rows) for c in range(cols) if grid[r][c] is None]
        _,_,r,c=min(options)
        grid[r][c]={"name":student["name"].strip(),"group":student.get("group","").strip()}
    result=[]
    for r in range(rows):
        for c in range(cols):
            s=grid[r][c]
            if s:
                result.append({"row":r+1,"column":c+1,"name":s["name"],"group":s["group"],
                               "conflicts":conflicts(r,c,s["group"])})
    return result

def main():
    p=argparse.ArgumentParser(description="Generate a classroom seating plan from CSV.")
    p.add_argument("roster"); p.add_argument("--rows",type=int,required=True); p.add_argument("--cols",type=int,required=True)
    p.add_argument("--seed",type=int,default=0); p.add_argument("--out",default="seating.csv")
    a=p.parse_args()
    try:
        with open(a.roster,newline="",encoding="utf-8-sig") as f: students=list(csv.DictReader(f))
        if not students or "name" not in students[0]: p.error("CSV must contain a name column")
        result=assign(students,a.rows,a.cols,a.seed)
        with open(a.out,"w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=["row","column","name","group","conflicts"]); w.writeheader(); w.writerows(result)
        print(f"Saved {len(result)} seats to {a.out}; adjacency conflicts: {sum(x['conflicts'] for x in result)}")
    except (OSError,ValueError) as e: p.error(str(e))
if __name__=="__main__": main()
