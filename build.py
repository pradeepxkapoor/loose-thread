"""Build script for the film and all 24 source drawings."""
import sys
import subprocess
from pathlib import Path
import localdeps

PLATES = ('hare', 'cloth', 'sedge', 'steed', 'ceramics', 'tram', 'liner',
          'cicada', 'seasons', 'brush', 'printshop')
MASTER = 'LOOSE-THREAD.mp4'
SHARE = 'LOOSE-THREAD-Share.mp4'
STEADY = ['-w', '1920', '--fps', '60', '--aa', '16', '--shutter', '0.5',
          '--crf', '15', '--preset', 'medium']
def run(stem, *args):
    print('Running', stem, *args, flush=True)
    subprocess.run([sys.executable,stem+'.py',*args],check=True)
def build(action):
    if action in ('art','all'):
        for stage in PLATES:run(stage)
        assert len(list(Path('art').glob('*.png')))>=24
    if action in ('sound','all'):run('score')
    if action == 'proof':
        from frames import moments
        run('film','-w','640','--aa','4',*map(str,moments))
    if action in ('master','all'):
        if not Path('work/music.wav').is_file():run('score')
        run('film',*STEADY,'--movie',MASTER)
    if action in ('stills','all'):run('frames')
    if action in ('share','all'):run('share')
    if action in ('verify','all'):
        run('audit',MASTER,'60')
        if Path(SHARE).is_file():run('verify',MASTER,SHARE)
        else:run('verify',MASTER)
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=('proof','art','sound','master','share','stills','verify','all'))
    build(parser.parse_args().action)
