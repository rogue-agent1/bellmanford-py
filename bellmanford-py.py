#!/usr/bin/env python3
"""Bellman-Ford shortest path (handles negative weights)."""
import argparse,json
def bellman_ford(vertices,edges,start):
    dist={v:float('inf') for v in vertices};dist[start]=0;prev={}
    for _ in range(len(vertices)-1):
        for u,v,w in edges:
            if dist[u]+w<dist[v]: dist[v]=dist[u]+w;prev[v]=u
    for u,v,w in edges:
        if dist[u]+w<dist[v]: return None,None
    return dist,prev
def main():
    p=argparse.ArgumentParser();p.add_argument("file");p.add_argument("start")
    a=p.parse_args();data=json.load(open(a.file))
    dist,prev=bellman_ford(data["vertices"],data["edges"],a.start)
    if dist is None: print("Negative cycle detected!")
    else:
        for n,d in sorted(dist.items(),key=lambda x:x[1]): print(f"  {n}: {d}")
if __name__=="__main__": main()
