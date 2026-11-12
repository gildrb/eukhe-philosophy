# Global scheduler for completion calls: bounded in-flight, backoff on rate limits.
import time, random as _rr
MAX_INFLIGHT = 10
_QUEUE = []      # H objects not yet started
_INFLIGHT = []   # H objects started


class H:
    def __init__(self, prompt, schema, model):
        self.p, self.s, self.m = prompt, schema, model
        self.h = None; self.res = None; self.err = None; self.fin = False
        self.tries = 0; self.not_before = 0
        _QUEUE.append(self)

    def wait(self, timeout=None):
        _drive(lambda: self.fin)
        if self.err is not None:
            raise RuntimeError(self.err)
        return self.res


def _transient(msg):
    m = msg.lower()
    return any(x in m for x in ('rate_limit', '429', 'overloaded', '529', 'timeout', 'timed out', '500', '502', '503', 'connection'))


def _drive(until):
    while not until():
        now = time.time()
        # start queued
        i = 0
        while len(_INFLIGHT) < MAX_INFLIGHT and i < len(_QUEUE):
            x = _QUEUE[i]
            if x.not_before <= now:
                _QUEUE.pop(i)
                x.h = completion(x.p, model=x.m, schema=x.s)
                _INFLIGHT.append(x)
            else:
                i += 1
        progressed = False
        for x in list(_INFLIGHT):
            st = x.h.done() if callable(x.h.done) else x.h.done
            if not st:
                continue
            _INFLIGHT.remove(x); progressed = True
            try:
                x.res = x.h.wait(); x.fin = True
            except Exception as e:
                msg = str(e); x.tries += 1
                if (_transient(msg) and x.tries < 12) or x.tries < 2:
                    x.not_before = time.time() + min(240, 20 * x.tries) + _rr.random() * 20
                    _QUEUE.append(x)
                else:
                    x.err = msg; x.fin = True
        if not progressed:
            time.sleep(1.5)


def call(prompt, schema, model=MODEL):
    return H(prompt, schema, model)


def wait_all(hs):
    _drive(lambda: all(h.fin for h in hs.values()))
    return {k: ({'_error': h.err} if h.err is not None else h.res) for k, h in hs.items()}
