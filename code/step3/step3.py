"""Hook the derived drivers into the step-2 joint likelihood."""
import numpy as np, fullcmb as F, joint as J, drivers
_de_shape = F.de_shape
def de_shape(kind, h, wb, wc, mp):
    if kind.startswith('drv_'):
        M = drivers.Drv(kind[4:], [h, wb, wc] + list(mp))
        if not M.ok: return None
        de = np.array(M.de, float)
        if not np.all(np.isfinite(de)) or de[0] <= 0: return None
        return M, M.zg, de / de[0]
    return _de_shape(kind, h, wb, wc, mp)
F.de_shape = de_shape
_bg = J.bg_funcs
J.bg_funcs = lambda kind, M, h, wb, wc: _bg('flag' if kind.startswith('drv_') else kind, M, h, wb, wc)
def evaluate(kind, x, detail=False):
    tot, info = J.evaluate(kind, x, detail)
    if detail and info is not None and kind.startswith('drv_') and hasattr(F, '_lastM'):
        pass
    return tot, info
