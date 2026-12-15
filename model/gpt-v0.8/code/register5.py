"""Maintain a single assumptions register and tie impact statements to computed trials."""
from final3 import *
def main():
 f=ROOT/'assumptions.csv'
 with f.open(encoding='utf8') as fp:
    d=csv.reader(fp);head=next(d);a={q[0]:q for q in d}
 def add(k,v,unit,status,src,effect):a[k]=[k,v,unit,status,src,effect]
 c=read('site_water')['cases']['nominal'];h=c['local'];t=read('propane_stress')
 p=c['annual']['hp_Mt_at_8760h']
 def values(x,nd=2):return ' / '.join(format(k,'.'+str(nd)+'f') for k in x)
 add('P26_deltaT',10,'K','Confirmed','P26 p.6 site cooling discharge. Individual application is Partial.','9 and 11 K caps, kg/s at same shaft load '+values([v['kg_s'] for v in c['rise_tests'].values()]))
 add('P26_volume',51000,'m3/h','Confirmed','P26 p.6 site cooling discharge, total','External break-even, m3/h, local cp=4 schedule '+values(h['external_flow_break_even_m3_h'][::2]))
 for k,v,source in [('P26_LNG',4.9,'P26 p.3 regulatory scope'),('EQ20_design',4.6,'EQ20 p.28 design')]:
    add(k,v,'Mt/y','Confirmed',source,'Comparison only. Equivalent fractions of HP maximum '+values([j*v/p for j in [.9,1.1]],6))
 add('ST19_total',373833261,'m3/y','Confirmed','ST19 p.4 historical discharge 2018','Historical mean m3/h only '+values([j*373833261/8760 for j in (.9,1.1)]))
 add('ST19_SP',34.26,'practical salinity','Partial','ST19 p.27 Rigg 1 depth 25. SA approximated by SR.','TEOS nominal minimum m3/h '+values([c['sensitivity'][k]['teos']['m3_h'] for k in ['SP-10%','SP+10%']]))
 add('water_pressure','0','dbar sea pressure','Unconfirmed','GSW evaluation pressure, 0 dbar relative to standard atmospheric pressure','Zero has no relative change. 30 and 35 dbar trials m3/h '+values([c['sensitivity'][k]['teos']['m3_h'] for k in ['p30','p35']]))
 add('R3_crossfeed','pure CH4 or N2','mass fractions','Unconfirmed','Incompatible end members only. No site assay inferred.','Component accumulation scales with hypothetical loss. See makeup_routes.json.')
 add('joint_derate','0.99999 and 0.01','relative to limit and absolute feed step','Unconfirmed','Numerical clearance from calculated capacity and separate recovery grid','No equipment meaning. See joint_cases.json and recovery_cases.json. No global maximum asserted.')
 a['kij_propane_pairs'][-1]='Zero base. Absolute perturbations reported for the three pairs individually.'
 for key,name,pair,eps in [('C2_C3','Ethane-Propane','ethane and propane',.01),('N2_C3','Nitrogen-Propane','nitrogen and propane',.05),('C1_C3','Methane-Propane','methane and propane',.05)]:
    ds=[t[name+' '+str(eps*j)]['change_MW'] for j in (-1,1)]
    add('zero_'+key,'0','dimensionless','Unconfirmed',pair+', baseline zero. '+('M15 tests the choice, no fitting.' if key=='C1_C3' else 'Unverified. No measurements used.'),'Zero has no relative shift. Absolute ±'+str(eps)+' gives ΔMW '+values(ds,7))
 with f.open('w',encoding='utf8',newline='') as fp:
    w=csv.writer(fp);w.writerow(head);w.writerows(a.values())
 counts=dict(collections.Counter(q[3] for q in a.values()))
 rev=read('review_audit');rev['counts']=counts;dump('review_audit',rev)
 print('Register',len(a),counts)
if __name__=='__main__':main()
