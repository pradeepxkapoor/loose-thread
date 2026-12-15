"""Make a compact H.264 version from the finished master, keeping the stereo soundtrack."""
import subprocess
from pathlib import Path
import sys
import localdeps
import imageio_ffmpeg

def share(source='LOOSE-THREAD.mp4', destination='LOOSE-THREAD-Share.mp4'):
    Path('work').mkdir(exist_ok=True)
    for stage in ['1','2']:
        cmd = [imageio_ffmpeg.get_ffmpeg_exe(),'-y','-nostdin','-hide_banner','-v','error',
               '-i',source,'-map','0:v:0','-c:v','libx264','-b:v','8000k','-threads','8',
               '-preset','medium','-pass',stage,'-passlogfile','work/share',
               '-pix_fmt','yuv420p','-x264-params','colorprim=bt709:transfer=bt709:colormatrix=bt709:keyint=120']
        if stage == '1':
            cmd += ['-an','-f','null','-']
        else:
            cmd += ['-map','0:a:0','-c:a','copy','-movflags','+faststart',destination]
        print('Encoding pass',stage,flush=True)
        subprocess.run(cmd,check=True)
    print(destination,Path(destination).stat().st_size,'bytes')

if __name__ == '__main__':
    share()
