from thermo import *
def h(T,P,x):
    return flash(float(T+C),float(P),x)[0]/(M@x)/1000
def raw():
    out={}
    for name,items in {
     'A':[(969466,-24,-9,8.7,pr),(627101,12,-21,62,z),(1606918,12,-21,21,pr),(434260,12,-21,20,lr),(463642,12,-21,44.01325,sr)],
     'B':[(505572,-55,-27,3.3,pr),(613706,-27,-53,62,scrub()[1]),(551308,-21,-53,21,pr),(434260,-21,-53,20,lr),(463642,-21,-53,44.01325,sr)]}.items():
        q=[m*(h(t,p,x)-h(u,p,x))/3.6e6 for m,t,u,p,x in items]
        out[name]=dict(MW_by_E5_row_hot_positive=q,residual_MW=sum(q),cold_in_molar_indicator=flash(items[0][1]+C,items[0][3],pr)[2],cold_out_molar_indicator=flash(items[0][2]+C,items[0][3],pr)[2])
    for k,a,t,b,flow,wi,wo in [('SW1',76,33,21.,4000000,6,16),('SW2',33,10,21.,26000000,6,12)]:
        Q=1606918*(h(a,b,pr)-h(t,b,pr))/3.6e6
        water=flow*4*(wo-wi)/3.6e6
        out[k]=dict(Q_PR_MW=Q,Q_water_MW=water,residual_MW=Q-water)
    dump('E5_energy',out)
    print(out)
if __name__=='__main__':raw()
