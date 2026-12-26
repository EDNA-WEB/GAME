import sherpa_onnx as so,soundfile as sf,sys
D='/tmp/dl/asr/sherpa-onnx-whisper-small/small-'
r=so.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',language='sk',task='transcribe',num_threads=1)
for f in sys.argv[1:]:
    x,sr=sf.read(f,dtype='float32');import numpy as np;x=np.concatenate([x*0,x,np.zeros(sr*2,np.float32)])[len(x)-sr//4 if len(x)>sr//4 else 0:];s=r.create_stream();s.accept_waveform(sr,x);r.decode_stream(s);print(f,s.result.text)
