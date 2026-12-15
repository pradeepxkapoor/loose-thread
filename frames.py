"""Select one full-bleed frame from each scene in the master."""
import subprocess
import sys
from pathlib import Path
import localdeps
from PIL import Image
import imageio_ffmpeg

moments = (1.03, 5.18, 10.71, 13.43, 15.61, 19.76, 22.91, 25.72, 28.92, 30.73,
           32.24, 35.36, 37.57, 42.45, 46.54, 49.11, 51.26, 53.52, 58.41, 62.54,
           66.34, 68.72, 70.58, 72.56, 75.19, 76.91, 79.38, 81.75, 84.37, 87.34)

def print_sheet(source='LOOSE-THREAD.mp4', folder='proof/stills'):
    tiles=Image.new('RGB',(3200,2160))
    Path(folder).mkdir(parents=True,exist_ok=True)
    for i,t in enumerate(moments):
        data = subprocess.check_output([imageio_ffmpeg.get_ffmpeg_exe(),'-nostdin','-v','error','-ss',str(t),
            '-i',source,'-an','-frames:v','1','-pix_fmt','rgb24','-f','rawvideo','-'])
        pic = Image.frombytes('RGB',(1920,1080),data)
        pic.save(Path(folder, f'{i+1:02}.jpg'), quality=96, subsampling=0)
        tiles.paste(pic.resize((640,360),Image.Resampling.LANCZOS), ((i%5)*640,(i//5)*360))
    tiles.save('LOOSE-THREAD-Frames.jpg',quality=94,subsampling=0)
    tiles.resize((1500,1013),Image.Resampling.LANCZOS).save('proof/gallery.jpg',quality=92)
if __name__ == '__main__':print_sheet()
