"""v0.9 continuation studies: disturbances that need a path from nominal, throughput capacity,
and the NG intermediate-temperature contour (A and B outlet setpoints)."""
import sys, pathlib, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from core9 import *
from study9 import summary


def main():
    t0 = time.time()
    ua, init, rdes, rows = design9()
    st = json.loads((OUT / 'study9.json').read_text())
    nom = np.array(st['nominal']['u'])
    out = {}

    def run(label, build, steps=5):
        res, path = continuation(build, nom, steps=steps)
        last = res['last']
        row = dict(reached=res['reached'], success=res['success'], path=path)
        if last is not None:
            row.update(summary(last))
            row['success'] = res['success']
        print(label, 'reached %.3f' % res['reached'], row.get('net_MW'), list(row.get('active', {})), '%.0fs' % (time.time() - t0), flush=True)
        return row

    z0 = z.copy()
    out['Flow+'] = run('Flow+ (+10 %)', lambda s: Fixed9('Flow+', kw=dict(F=feed * (1 + .1 * s)), ua=ua, init=nom, sh=SH9, des=DES9), 10)
    out['C2-'] = run('C2- (x_C2 0.052)', lambda s: Fixed9('C2-', kw=dict(X=z0 + s * np.array([.005, -.005, 0., 0.])), ua=ua, init=nom, sh=SH9, des=DES9), 5)
    out['Sea+ full feed'] = run('Sea 9 C, full feed', lambda s: Fixed9('Sea+', kw=dict(water=6. + 3. * s), ua=ua, init=nom, sh=SH9, des=DES9), 6)
    from hardware import getfrac
    lim = getfrac('Sea+ limited')
    out['Sea+ limited'] = run('Sea 9 C, v0.8 reduced feed', lambda s: Fixed9('Sea+ limited', kw=dict(water=6. + 3. * s, F=feed + s * (lim['F'] - feed)), ua=ua, init=nom, sh=SH9, des=DES9), 6)
    # Throughput capacity at 6 C seawater: largest feed fraction with an accepted solution.
    out['capacity'] = dict(feed_fraction=1 + .1 * out['Flow+']['reached'], note='largest accepted step of the Flow+ path')
    save('study9b', out)
    # NG intermediate temperatures, +-1.5 K around the design targets. Every point is reached by
    # continuation in 0.125 K steps: first along A at B = -53 C, then along B from each A point.
    ta_list = [-22.5, -22., -21.5, -21., -20.5, -20., -19.5]
    tb_list = [-54.5, -54., -53.5, -53., -52.5, -52., -51.5]
    grid = {(-21., -53.): st['nominal']}
    axis = {-21.: nom.copy()}

    def walk(a0, b0, a1, b1, u_start):
        n = max(1, int(round(max(abs(a1 - a0), abs(b1 - b0)) / .125)))
        build = lambda s: Fixed9('ends', ua=ua, init=u_start, sh=SH9, des=DES9,
                                 ends=(a0 + s * (a1 - a0), b0 + s * (b1 - b0), -80., -155.))
        res, _ = continuation(build, u_start, steps=n, max_halvings=3)
        return res

    for direction in (+1, -1):
        prev, a_prev = nom.copy(), -21.
        for ta in sorted([t for t in ta_list if (t + 21.) * direction > 0], key=lambda t: abs(t + 21.)):
            res = walk(a_prev, -53., ta, -53., prev)
            if not res['success']:
                break
            prev, a_prev = np.array(res['last']['sol']['u']), ta
            axis[ta] = prev; grid[(ta, -53.)] = summary(res['last'])
    for ta, u_a in sorted(axis.items()):
        for direction in (+1, -1):
            prev, b_prev = u_a.copy(), -53.
            for tb in sorted([t for t in tb_list if (t + 53.) * direction > 0], key=lambda t: abs(t + 53.)):
                res = walk(ta, b_prev, ta, tb, prev)
                if not res['success']:
                    break
                prev, b_prev = np.array(res['last']['sol']['u']), tb
                grid[(ta, tb)] = summary(res['last'])
        print('A', ta, 'points', sum(1 for k in grid if k[0] == ta), '%.0fs' % (time.time() - t0), flush=True)
    rows_out = [dict(A_C=k[0], B_C=k[1], **v) for k, v in sorted(grid.items())]
    save('ends_grid9', rows_out)
    best = min((r for r in rows_out if r.get('success')), key=lambda r: r['net_MW'])
    out['ends_optimum'] = dict(A_C=best['A_C'], B_C=best['B_C'], net_MW=best['net_MW'],
                               saving_vs_design_targets_MW=st['nominal']['net_MW'] - best['net_MW'])
    save('study9b', out)
    print('done %.0fs' % (time.time() - t0), out['ends_optimum'], flush=True)


if __name__ == '__main__':
    with threadpool_limits(limits=1):
        main()
