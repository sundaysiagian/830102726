"""Test reserve recovery. Two mutually exclusive external loss hypotheses."""
from routing7 import *
def main():
 with threadpool_limits(limits=1):
    q=value('control_laws');env=value('envelope');old=value('routing7')
    rows=[];results={};residuals=[]
    for n in value('reviewed'):
        r,m=setup(n,env,q);results[n]={}
        for k in ('scaled','constant'):
            a=dynamics(r,m,trim=True,external_loss=None if k=='scaled' else loss0)
            if n=='nominal' and k=='scaled':
                loss0=a['solution']['loss'];f0=a['V_fraction']
            results[n][k]=a
            s=a['solution'];b=a['grade_B']
            grade0=b['liquid']+f0*(b['vapour']-b['liquid'])
            grade_drift=(.90-grade0)*s['loss']*3600
            mass_drift=(.0001*s['pre']-s['loss'])*3600
            wh=old[n]['proposed']
            rows.append([n,k,a['ratio'],s['loss'],s['pre'],a['V_fraction'],a['grade_A']['p'],b['p'],*(np.array([a['grade_A']['p'],b['p']])-a['initial_pressure']),
              a['min_gap'],a['min_sh'],a['passes_extra_0p2'],a['change_kW'],a['change_kW']-wh['change_kW'] if k=='scaled' else None,
              mass_drift,grade_drift,a['water'].get('m3_h'),a['residual'],max(abs(a['outer']))])
            for unit,v in {**a['residuals'],'Boundary':a['outer']}.items():residuals.append([n,k,unit,*v])
            print('Trim',n,k,a['passes_extra_0p2'],a['change_kW'],a['min_sh'],a['ratio'],flush=True)
        dump('trim7',results)
    save_csv('trim7','case hypothesis R3 loss_kg_s ref_kg_s vapour_share pA_bara pB_bara delta_A_bar delta_B_bar gap_K sh_K reserve_pass delta_kW cost_trim_kW stock_drift_fixed_R3_kg_h C2_drift_fixed_vapour_share_kg_h water_m3_h solver_maxres max_outer',rows)
    save_csv('trim7_balances','case hypothesis unit kg_s CH4_mol_s C2_mol_s C3_mol_s N2_mol_s MW',residuals)
if __name__=='__main__':main()
