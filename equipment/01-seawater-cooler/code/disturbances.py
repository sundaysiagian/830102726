"""Point 4: effect of each disturbance on the gas outlet temperature, seawater flow held at design.
Point 7: the objective J at the design point.

Run: python disturbances.py      (needs numpy; uses model_v2.py and eos.py in this folder)
"""
import model_v2 as M

K = 273.15
Q, m, Tso, d1, d2, UA = M.design(8.6)        # design point from point 3: m = 36.3 kg/s, UA = 80.9 kW/K
base = M.operate(m, UA)[0] - K
print(f'Seawater flow held at design m = {m:.1f} kg/s, UA = {UA/1e3:.1f} kW/K. Base gas outlet = {base:.2f} C\n')

print('Disturbance                 value      gas outlet (C)')
for label, kw in [('seawater inlet Tsi', dict(Tsi=4 + K)), ('seawater inlet Tsi', dict(Tsi=8 + K)),
                  ('gas inlet Tin', dict(Tin=35 + K)), ('gas inlet Tin', dict(Tin=45 + K))]:
    val = list(kw.values())[0] - K
    print(f'{label:26s} {val:5.0f} C     {M.operate(m, UA, **kw)[0] - K:6.2f}')

F0 = M.F
for f in (0.9, 1.1):                          # gas flow +-10 %
    M.F = F0 * f
    print(f'{"gas flow F":26s} {f*100:5.0f} %     {M.operate(m, UA)[0] - K:6.2f}')
M.F = F0
print(f'{"UA (fouling)":26s} {-10:5.0f} %     {M.operate(m, UA * 0.9)[0] - K:6.2f}')

# point 7: J = pump power + extra plant compressor power
cP = 9.81 * 55.0 / 0.75 / 1e3                 # kW per kg/s: head 55 m (Coyle & Patel 2005), efficiency 0.75 (assumption)
k_plant = 6.99                                # kW per K, from the PR plant model (see README)
To = M.operate(m, UA)[0]
print(f'\nPoint 7 at design: pump term {cP:.3f} kW/(kg/s) x {m:.1f} = {cP*m:.2f} kW, '
      f'plant term {k_plant} x ({To-K:.2f} - 13) = {k_plant*(To-K-13):.2f} kW')
