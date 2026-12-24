import wave,json,sys
from piper import PiperVoice,SynthesisConfig
v=PiperVoice.load('voz/vits-piper-pt_BR-faber-medium/pt_BR-faber-medium.onnx')
L=json.load(open('falas.json'));only=sys.argv[1:]
for k,s in L.items():
    if only and k not in only: continue
    with wave.open(f'voz/{k}.wav','wb') as w: v.synthesize_wav(s,w,syn_config=SynthesisConfig(length_scale=.84,noise_scale=.8,noise_w_scale=.9))
    w=wave.open(f'voz/{k}.wav');print(k,round(w.getnframes()/w.getframerate(),2),s)
