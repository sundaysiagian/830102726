"""Recalculate the integrated control study on the packaged steady-state results."""
import importlib,os
os.environ['OPENBLAS_NUM_THREADS']='1'
if __name__=='__main__':
    for step in ['kernel8','dynamic8','verify8','endpoint8','march8','refine8','robust8','water8','review8','reader3','audit7']:
        print('Starting',step,flush=True)
        importlib.import_module(step).main()
