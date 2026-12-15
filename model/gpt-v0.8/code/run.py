import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from basis import *
import importlib
def run(save=lambda tag: None):
    (ROOT/'results').mkdir(exist_ok=True)
    (ROOT/'figures').mkdir(exist_ok=True)
    audit()
    save('A')
    for step in ['calibrate','validate','sr_review']:
        importlib.import_module(step).main()
    from raw import raw
    raw()
    import independent
    independent.main()
    import density4,compare4
    density4.main()
    compare4.binaries()
    save('B')
    import feedcool
    feedcool.main()
    import segmented_c1
    segmented_c1.main()
    save('C1')
    from cores import study
    for i in range(2,6):
        study(i)
        save('C'+str(i))
    import plant
    plant.main()
    for i in range(6,12):save('C'+str(i))
    save('C')
    save('D')
    for step in ['studies','maps','experiments','sensitivity','screen','control','tuning','audit','operation','variable_pressure','held','checks']:
        importlib.import_module(step).main()
    for step in ['dispatch','nlp3','reconcile','profile3','uncertain3','interfaces3']:
        print('Starting',step,flush=True)
        mod=importlib.import_module(step)
        if step=='nlp3':mod.check()
        else:mod.main()
    save('E')
    for step in ['soc3','utilities3','cooling3','water_soc3','responses3']:
        print('Starting',step,flush=True)
        importlib.import_module(step).main()
    import pressure4,soc4
    pressure4.main()
    soc4.main()
    import joint5
    joint5.main()
    import recover5
    recover5.main()
    import policy6,inventory6
    policy6.main()
    inventory6.main()
    import envelope6
    envelope6.main()
    import volume6
    volume6.main()
    import reserve6
    reserve6.main()
    save('F')
    import report
    report.main()
    import final3
    final3.main()
    import audit3,notes3
    audit3.main()
    notes3.main()
    compare4.plant()
    import report4
    report4.main()
    import site5,summer5
    site5.main()
    summer5.main()
    summer5.inventory()
    import validate5,register5,gerg5,boundary5
    validate5.main()
    register5.main()
    gerg5.main()
    boundary5.main()
    import update5
    update5.main()
    import review6
    review6.main()
    for step in ['path7','reopt7','capacity7','routing7','trim7','round7','grade7','grid7','sourcephase7','second7','review7','kernel8','dynamic8','verify8','endpoint8','march8','refine8','robust8','water8','review8']:
        print('Starting',step,flush=True)
        importlib.import_module(step).main()
    import reader3
    reader3.main()
    import audit7
    audit7.main()
    save("G")

if __name__=='__main__':run()



