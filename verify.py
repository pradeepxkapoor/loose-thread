"""Verify metadata, presentation timing and the stereo mix in one or both MP4s."""
import localdeps
import imageio_ffmpeg as ff
import subprocess as sp
from pathlib import Path
import sys,struct,hashlib
def u32(buf,n=0):return int.from_bytes(buf[n:n+4],'big')
def atoms(buf):
    pos=0
    while pos+8<=len(buf):
        k=u32(buf,pos)
        if k<8:break
        yield buf[pos+4:pos+8],buf[pos+8:pos+k]
        pos+=k
def timing(path):
    with open(path,'rb') as stream:
        name=None
        while name!=b'moov':
            k,name=struct.unpack('>I4s',stream.read(8))
            assert name!=b'mdat','Fast start required for delivery'
            boxes=stream.read(k-8)
    tracks=[dict(atoms(t)) for name,t in atoms(boxes) if name==b'trak']
    assert len(tracks)==2
    info={}
    for track in tracks:
        mdia=dict(atoms(track[b'mdia']))
        kind=mdia[b'hdlr'][8:12]
        head=mdia[b'mdhd']
        freq=u32(head,12)
        table=dict(atoms(dict(atoms(mdia[b'minf']))[b'stbl']))
        desc=table[b'stsd']
        codec=desc[12:16]
        stts=table[b'stts']
        count=u32(table[b'stsz'],8)
        entries=[(u32(stts,8+8*i),u32(stts,12+8*i)) for i in range(u32(stts,4))]
        assert sum(n for n,d in entries)==count
        dur=sum(n*d for n,d in entries)/freq
        if kind==b'vide':
            w,h=struct.unpack('>HH',desc[40:44])
            assert (w,h,codec)==(1920,1080,b'avc1')
            assert count==5400 and dur==90. and len(entries)==1
            assert entries[0][1]*60==freq
            assert b'nclx\x00\x01\x00\x01\x00\x01' in desc
            print('Video',w,h,codec,count,'frames',dur,'seconds, constant 60 fps, BT.709')
        else:
            assert kind==b'soun' and codec==b'mp4a'
            assert freq==48000 and int.from_bytes(desc[32:34],'big')==2
            assert abs(dur-90)<.045
            print('Audio',freq,'Hz stereo',codec,count,'packets')
        info[kind]=codec
    assert set(info)=={b'vide',b'soun'}
def verify(p):
    print('Checking',p,Path(p).stat().st_size,'bytes')
    timing(p)
    data=sp.check_output([ff.get_ffmpeg_exe(),'-v','error','-xerror','-i',p,'-map','0:a:0','-f','s16le','-'])
    assert 0<=len(data)//4-90*48000<=1024
    sha=hashlib.sha256(data).hexdigest()
    print('Audio SHA-256',sha,flush=True)
    return sha
if __name__=='__main__':
    assert len(sys.argv)>1
    if len({verify(p) for p in sys.argv[1:]})!=1:
        raise RuntimeError('Audio changed during the sharing encode')
    print('Verified')
