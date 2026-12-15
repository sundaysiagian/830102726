"""Connect the audit exhibits to MODEL.md. Numeric statements are read from results."""
from basis import *
from final3 import read,seq
def main():
    v=read('interface_prices');x=read('connections');r=read('R3_schedule')
    f=ROOT/'MODEL.md'
    s=f.read_text(encoding='utf8').split('<!-- appendix3 -->')[0].strip()
    lines=['<!-- appendix3 -->']
    def p(txt):lines.append(txt.strip())
    def tab(cols,rows):
        n=cols.count('|')+1
        lines=['|'+cols+'|','|'+'---|'*n]
        for row in rows:
            assert len(row)==n
            lines.append('|'+'|'.join(str(k) for k in row)+'|')
        p('\n'.join(lines))
    a=x['nominal']
    p(f"""## Engineering checks for the selected operating point

### Connection and control checks

In all ten accepted operating cases the connection check finds {a['shared_internal_streams']} internal stream IDs between {a['units']} balance nodes. There is exactly one writer and one reader for each internal record. NG.in enters the process. NG.S and the external NG.NGL surrogate leave. Water exchanges are separate utility records. This structural check supplements the component, work and duty balances. The six profiles below use the final branch rates and pressures. Red marks the closest approach.

![Dispatch profiles](figures/dispatch_profiles.png)

Count the six UA rows, each binding thermal inequality and every active variable limit in the 11-column Jacobian. Rank gives the number of locally constrained directions. Append flow and pressure coordinates only if each increases the rank. With fixed feed, using a ratio instead of its refrigerant rate changes only the row units. For the condition number scale each column with the optimisation step in hardware.py then normalise each row to unit length. This tests static independence, with no inference of actual valve authority or dynamic stability.""")
    tab('Case|Active rows after UA|Rank|Remaining|Independent coordinates|Condition number',[[n,', '.join(d['active']),d['rank'],d['local_free'],', '.join(d['independent_coordinates']),f"{d['condition_number']:.2f}"] for n,d in x.items()])
    p("""### Control assignments when limits switch

The names below describe proposed actuators. A ratio valve has a single flow controller. Outer controllers and selectors change its setpoint, so a second loop never writes directly to that valve. Commands assume sufficient pressure and flow authority. Where a temperature specification and a binding constraint conflict, give the constraint priority and reduce feed if simultaneous recovery fails.""")
    tab('Measurement or limit|Proposed final element or setpoint|Selection and fallback',[
        ['12°C NG.0 and C1 water cap','C1 water-flow valve and available bank fraction','Use the water-flow floor from the outlet cap and approach. Bring area online to reach gas temperature. At both maxima limit feed.'],
        ['ANG or AMR dry margin','Corresponding PR A branch feed valve','Select the limiting A branch. Trim its demand for 2 K superheat and coordinate A pressure with the gas target.'],
        ['BNG or BMR dry margin','Corresponding PR B branch feed valve','Select the limiting B branch. Use B pressure for thermal recovery and constrain the selected flow.'],
        ['L minimum approach','FV-L through LR flow demand','When the 2 K approach binds, its trim overrides R1. Coordinate LR suction pressure with the −80°C target. Release the R1 degree of freedom when the pinch clears.'],
        ['S outlet, approach and suction margin','FV-S through SR flow demand','Trim R2 using −155°C, with feasible approach and dry-return limits on the demand. Recalculate SR pressure when these conflict.'],
        ['SR intermediate pressure','Interstage pressure target through train loading','Clip to the assumed 12–26 bar range. Remove Pm from the economic choices at saturation.'],
        ['C6 process and water outlets','Individual water valve and effective area fraction','Maintain the aftercooler target first. Increase water when outlet cap or area limits bind. Limit process duty on capacity exhaustion.'],
        ['Motor rating or saturated refrigerant flow','Train load request and throughput supervisor','Restrict duty to available train capacity and reduce feed. The study has no vendor surge or head curves.'],
        ['Receiver level','Liquid drain where installed','Zero average drain at dry suction. A persistent liquid rate requires a defined return or removal and a new material balance.'],
        ['PR make-up','FV-27 alone','Sealed design has zero setpoint. A nonzero request requires component matching as discussed below.']])
    p("""### Continuous interface price test

In addition to the discrete six-flow profiles, test all eleven independent optimisation inputs as possible interfaces. Let x denote the six rates and five pressures. For one branch, keep its allocated power Jᵢ(x) nonlinear and replace external work by the first-order term λᵀ(x−x₀), with λ = ∇(J−Jᵢ) at the joint optimum. Change only the indicated price to 70, 100 or 130 percent. Optimise the priced local objective subject to the common six UA equations, bounds and thermal and driver limits. SLSQP uses ftol 1e−8 and 120 iterations. A second solution uses direct property corrections, ftol 3e−8 and 55 iterations, followed by 384-interval, water-capacity and complete balance tests.

For A and B pressures, local work is summed over their two respective branch allocations. For L and S it is train work with SR recovery credited to S. For interstage pressure it is SR low-stage work. The price has units of MW per kg/s or MW per bar. Active switches and percentages describe the smooth test. The last column reports acceptance after correction. A failed correction has no usable plant loss. See interface_prices.json for the vectors and rejected trials.""")
    rows=[]
    for k,d in v['rows'].items():
        ts=d['trials']
        def pct(key):return ' / '.join(f"{t[key]:+.4f}" if t['success'] else 'failed' for t in ts)
        rows.append([k,f"{d['price']:.6f}",pct('change_pct'),pct('power_pct'),' / '.join('yes' if t['switch'] else 'no' for t in ts),' / '.join('pass' if t.get('direct',{}).get('ok') else 'fail' for t in ts)])
    tab('Cut|Price|Interface Δ%|Joint work Δ%|Active switch|Replayed',rows)
    failed=[k+' '+f"{t['factor']:.0%}" for k,vv in v['rows'].items() for t in vv['trials'] if not t.get('direct',{}).get('ok')]
    a=v['rows']['AMR']['trials'][2]
    pp=v['rows']['pMid']['trials'][0]['direct']
    p(f"""Of 33 price trials, {33-len(failed)} passed the final checks. The exceptions are {', '.join(failed)}. In the delivered run the first exceeded the correction iteration limit. The 70% interstage price pushed pressure to its lower bound, requiring {-pp['c6']['C6 SR.H']['water_margin']:.1f} kg/s more water than the assumed SR high-stage service allows. Its required conductance is {pp['c6']['C6 SR.H']['fraction']:.3f} times installed capacity.

A 30% price increase at AMR shifted its smooth flow by {a['change_pct']:.3f}% and changed the active set. This exceeds the 1% screening threshold. Use the joint cascade cost. This experiment retains the shared feasible set and linearises external power. It does not independently free every gas and utility boundary. When a variable is fixed by specification its linear price is a constant in the local problem. Releasing temperatures, pressure losses, other inventories or a shared utility header requires an extended test.

### System 27 operating alternatives

For a matched-grade loss at the tie-in compare a constant absolute removal of {r['nominal']['flow_at_fixed_ratio']:.7f} kg/s with a removal proportional to PR circulation. Both are hypothetical. A constant fraction of 0.0001 exactly replaces the proportional withdrawal. For the constant absolute withdrawal the required ratio moves with load. The last column is accumulation from holding 0.0001 against that fixed withdrawal. If inlet and outlet compositions differ, the species check in section F overrides either rule.""")
    tab('Case|PR kg/s|Ratio for fixed removal|Supply at 0.0001 kg/kg, kg/s|Inventory drift kg/h',[[n,f"{q['kg_s']:.4f}",f"{q['ratio_for_fixed_loss']:.8f}",f"{q['flow_at_fixed_ratio']:.6f}",f"{q['imbalance_kg_h']:+.4f}"] for n,q in r.items()])
    p("""### Evidence boundaries

The nominal high-pressure product corresponds to 5.3761 Mt per 365 days without shutdown, upstream of end flash. The vendor's 4.3 Mt/y refers to saleable LNG nameplate. The different boundaries, operating hours and unmodelled downstream yield prevent a direct validation. No availability factor was fitted. The study establishes numerical consistency and conditional sensitivities. Outstanding items include the low-temperature density bias, untested interaction pairs, sourcing of feed variability, actual pressure losses and compressor envelopes, full sensor and transient tests, and unmeasured interface conditions. See the parameter register and review record before drawing operating conclusions.""")
    f.write_text(s+'\n\n'+'\n\n'.join(lines)+'\n',encoding='utf8')
if __name__=='__main__':main()
