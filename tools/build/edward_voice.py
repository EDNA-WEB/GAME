"""Rebuild only kid lines. Requires kokoro-onnx==0.7.0, onnx and soundfile.
Pass a directory with kokoro-v1.0.onnx and voices-v1.0.bin (model-files-v1.0).
"""
import base64
import gzip
import io
import json
from pathlib import Path
import sys
import numpy as np
import onnx
import onnxruntime as rt
import soundfile as sf
from kokoro_onnx import Kokoro

root = Path(__file__).resolve().parents[2]
assets = Path(sys.argv[1])
pack = root / 'game/a/voice.json'
lines = json.loads(gzip.decompress(base64.b64decode(json.loads(pack.read_text())[0])))
samples = ['A club of one. We could be twins.', 'Please... just let me go home.',
           'Leave me alone!', 'Great. I locked myself in. Genius.']
# Expose Kokoro's actual per-token frame counts before the alignment sum.
model = onnx.load(assets / 'kokoro-v1.0.onnx')
node = next(n for n in model.graph.node if n.name == '/encoder/CumSum')
model.graph.node.append(onnx.helper.make_node('Identity', [node.input[0]], ['duration']))
model.graph.output.append(onnx.helper.make_tensor_value_info('duration', onnx.TensorProto.INT64, [None]))
# Raise the predicted fundamental before neural synthesis. Duration, consonants
# and breath noise are kept on the original timeline (no playback rate change).
pitch = next(n for n in model.graph.node if n.name == '/encoder/F0_proj/Conv')
for name in pitch.input[1:]:
    weight = next(w for w in model.graph.initializer if w.name == name)
    weight.CopyFrom(onnx.numpy_helper.from_array(onnx.numpy_helper.to_array(weight) * 1.24, name))
options = rt.SessionOptions()
options.add_session_config_entry('session.set_denormal_as_zero', '1')
options.intra_op_num_threads = 1
session = rt.InferenceSession(model.SerializeToString(), options)
del model
voices = assets / 'voices-v1.0.bin'
tts = Kokoro.from_session(session, str(voices))
bank = np.load(voices)
# Mix timbre and prosody separately. Keep the original sample rate.
style = .50 * bank['am_puck'] + .35 * bank['af_sky'] + .15 * bank['af_bella']
style[..., 128:] = .17 * bank['am_puck'][..., 128:] + .65 * bank['af_sky'][..., 128:] + .18 * bank['af_bella'][..., 128:]
sr = 24000


def render(text):
    phon = [p for p in tts.tokenizer.phonemize(text) if p in tts.tokenizer.vocab]
    tokens = tts.tokenizer.tokenize(''.join(phon))
    pace = .94 if '...' in text or '…' in text else 1.01 if '!' in text else .98
    audio, lengths = tts._infer(tokens, tts._style_for(style, len(tokens)), pace)
    assert len(lengths) == len(tokens) + 2
    edges = np.cumsum(lengths) * len(audio) / sum(lengths)
    active = np.flatnonzero(abs(audio) > .009)
    start, end = max(0, active[0] - 1000), min(len(audio), active[-1] + 2400)
    cues = []
    for i, p in enumerate(phon):
        if p in 'mbpoʊuɔ':
            cues.append([round((edges[i] - start) / 24), round((edges[i+1] - start) / 24), p])
    a = audio[start:end]
    a *= np.minimum(1, np.arange(len(a))[::-1] / 1200)
    a = np.tanh(a * min(6, .13 / max(1e-5, np.mean(a*a)**.5))) * .91
    buf = io.BytesIO()
    sf.write(buf, a, sr, format='MP3', bitrate_mode='CONSTANT', compression_level=.76)
    return [round(len(a)/sr, 3), base64.b64encode(buf.getvalue()).decode(), cues]


for i, key in enumerate(k for k in lines if k.startswith('kid|')):
    cache = assets / f'edward-{i}.json'
    if not cache.exists():
        cache.write_text(json.dumps([key, render(key[4:])]))
    name, record = json.loads(cache.read_text())
    assert key == name
    if i % 20 == 0:
        print(i, key, record[0], len(record[1]), flush=True)
    if key[4:] in samples:
        folder = root / 'docs/hlas'
        folder.mkdir(parents=True, exist_ok=True)
        for tag, entry in [('before', lines[key]), ('after', record)]:
            path = folder / f'{samples.index(key[4:])+1}-{tag}.mp3'
            if tag != 'before' or not path.exists():
                path.write_bytes(base64.b64decode(entry[1]))
    lines[key] = record
raw = gzip.compress(json.dumps(lines, ensure_ascii=False).encode(), 6, mtime=0)
data = json.dumps([base64.b64encode(raw).decode()])
assert len(data) < 50_000_000
pack.write_text(data)

# The house tour is stored separately as uncompressed JSON.
tour_file = root / 'game/a/voice_x.json'
tour = json.loads(tour_file.read_text())
for key in tour:
    if key.startswith('kid|'):
        tour[key] = render(key[4:])
tour_file.write_text(json.dumps(tour, ensure_ascii=False))
