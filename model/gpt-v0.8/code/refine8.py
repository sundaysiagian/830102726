"""Half-step repeat of the borderline 0.5 percent throughput reduction."""
from march8 import *
def main():
 with threadpool_limits(limits=1):
    m=network();ref=Replay()
    stats={};data=[]
    for method in [False,True]:
        rows,s=path(m,ref,'feed-',method,.025)
        stats['nonlinear' if method else 'local']=s;data+=rows
        print(method,s,flush=True)
    dump('refine8',stats)
    save_csv('refine8','case nonlinear dt_s t_s min_K limiting delta_product_K net_MW relative_UA mass_kg_s max_component_mol_s energy_error_MW R1_SP R2_SP',data)
if __name__=='__main__':main()
