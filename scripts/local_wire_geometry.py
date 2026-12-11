"""Read-only wire geometry: do not equate a global net with a drawn path."""
import math

def unconnected_non_nc_pins(components,pin_map):
    """A native pin ID proves existence, not connectivity; require a net."""
    return sorted(f'{ref}.{p["n"]}' for ref,c in components.items() for p in c.get('pins',[])
                  if not p.get('nc') and not pin_map.get(f'{ref}.{p["n"]}',('',False))[0])

def point_segment_distance(x,y,s):
    dx,dy=s['x2']-s['x1'],s['y2']-s['y1']
    den=dx*dx+dy*dy
    t=max(0,min(1,((x-s['x1'])*dx+(y-s['y1'])*dy)/den)) if den else 0
    return math.hypot(x-s['x1']-t*dx,y-s['y1']-t*dy)

def connected_path_lengths(segments):
    """Connected components within each native lineGroup, never across gaps.

    A branch tree is total drawn length (not claimed to be pin-to-pin length).
    Source segments already split at electrical branches in this editor.
    """
    parents=list(range(len(segments)))
    def root(i):
        while parents[i]!=i:parents[i]=parents[parents[i]];i=parents[i]
        return i
    for i,a in enumerate(segments):
        for j,b in enumerate(segments[:i]):
            if a['group']!=b['group']:continue
            if any(point_segment_distance(x,y,b)<1e-8 for x,y in [(a['x1'],a['y1']),(a['x2'],a['y2'])]) or any(point_segment_distance(x,y,a)<1e-8 for x,y in [(b['x1'],b['y1']),(b['x2'],b['y2'])]):
                parents[root(i)]=root(j)
    out={}
    for i,s in enumerate(segments):
        key=f"{s['group']}:{root(i)}";out[key]=out.get(key,0)+s['len']
    return out
