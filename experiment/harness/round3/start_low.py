"""start_low.py ISO_TIME WORKERS : copy of start_guarded.py for the 48 low effort runs (rep 2). Guard lines go to
guard_low.log, runs to run_low.log, and STOP is also created MAX_MINUTES after the start. Waits, then runs them while a guard watches the Codex allowance.

STOP stays in place until the start. The guard creates STOP again when any window reaches LIMIT percent, when the
allowance cannot be read twice in a row, or when two runs are NOT COUNTED. Runs in progress then finish.
A file named CANCEL ends the wait without starting anything."""
import os, subprocess, sys, time
from datetime import datetime
from pathlib import Path
import allowance

H = Path(__file__).resolve().parent
LIMIT, SHORT_LIMIT, EVERY, PAUSE = 25, 25, 180, 30
LOG, GUARD = 'run_low.log', 'guard_low.log'
MAX_MINUTES = 45
IDS = [l.split(',')[0] for l in (H / 'runs.csv').read_text().split() if l.split(',')[2:4] == ['tasks', '2']]
assert len(IDS) == len(set(IDS)) == 48, len(IDS)


def command(workers):
    return [sys.executable, 'run.py', 'gpt-6.3-astra', 'low', workers, *IDS]


def say(text):
    with open(H / GUARD, 'a', encoding='utf8') as f:
        f.write(time.strftime('%Y-%m-%d %H:%M:%S ') + text + '\n')


def usage():
    w = allowance.windows(allowance.read())
    return w, ', '.join(f'{n} {u:g}% of {m} min' for n, (u, m, _) in w.items() if n != 'main.primary' or len(w) == 1)


def wait_until(t):
    while time.time() < t:
        if (H / 'CANCEL').exists():
            say('CANCEL found, nothing started')
            return False
        time.sleep(min(PAUSE, max(0.05, t - time.time())))
    return True


def main(when, workers):
    say(f'guarded start waiting, pid {os.getpid()}, start {when}, {workers} workers, limit {LIMIT}%')
    t = datetime.fromisoformat(when).timestamp()
    failed = 0
    while True:
        if not wait_until(t):
            return
        try:
            w, text = usage()
        except Exception as e:
            failed += 1
            say(f'allowance not read ({type(e).__name__}: {str(e)[:120]})')
            if failed == 2:
                say('NOT STARTED: allowance unreadable twice')
                return
            t = time.time() + PAUSE
            continue
        failed = 0
        short = [r for u, m, r in w.values() if m and m < 1440 and u >= SHORT_LIMIT and r]
        if short:
            t = max(short) + 60
            say(f'short window in use ({text}), waiting for its reset')
            continue
        if any(u >= LIMIT for u, _, _ in w.values()):
            say(f'NOT STARTED: allowance at the limit ({text})')
            return
        break
    (H / LOG).touch()
    begin = (H / LOG).stat().st_size
    (H / 'STOP').unlink(missing_ok=True)
    say(f'starting, allowance {text}')
    with open(H / LOG, 'a', encoding='utf8') as f:
        p = subprocess.Popen(command(workers), cwd=H, stdin=subprocess.DEVNULL, stdout=f, stderr=f,
                             creationflags=getattr(subprocess, 'BELOW_NORMAL_PRIORITY_CLASS', 0))
    failed, stopped, last = 0, False, time.time()
    started = last

    def stop(why):
        (H / 'STOP').touch()
        say(f'GUARD STOP: {why}. Runs in progress will finish')
        return True
    while p.poll() is None:
        time.sleep(min(5, EVERY))
        if stopped:
            continue
        with open(H / LOG, encoding='utf8', errors='replace') as f:
            f.seek(begin)
            missed = sum(l[5:].lstrip().startswith("NOT COUNTED") for l in f)
        if missed >= 2:
            stopped = stop('two runs NOT COUNTED')
        elif time.time() - started >= MAX_MINUTES * 60:
            stopped = stop(f'{MAX_MINUTES} minutes since the start')
        elif time.time() - last >= EVERY:
            last = time.time()
            try:
                w, text = usage()
                failed = 0
                say(f'guard: {text}')
                if any(u >= LIMIT for u, _, _ in w.values()):
                    stopped = stop(f'allowance {text}')
            except Exception as e:
                failed += 1
                say(f'guard: allowance not read ({type(e).__name__}: {str(e)[:120]})')
                if failed == 2:
                    stopped = stop('allowance unreadable twice in a row')
    try:
        say(f'allowance after: {usage()[1]}')
    except Exception as e:
        say(f'allowance after not read ({type(e).__name__})')
    say(f'finished, exit {p.returncode}, stopped early {stopped}')


if __name__ == '__main__':
    os.chdir(H)
    os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    os.environ['PYTHONUNBUFFERED'] = '1'
    try:
        main(sys.argv[1], sys.argv[2])
    except BaseException as e:  # if the guard itself breaks, no new run may begin
        (H / 'STOP').touch()
        say(f'GUARD BROKE, STOP created: {type(e).__name__}: {str(e)[:200]}')
        raise
