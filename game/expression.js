// Mix against the animated face rather than replacing the five authored shapes.
// Channels: lids, smile, jaw, brow lift, brow pinch, pucker, stretch, half smile, one brow, press.
const poses = {
  neutral:  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  fear:     [0, -.26, .33, .85, .21, .03, .41, 0, .13, 0],
  anger:    [.19, -.32, .03, 0, 1, 0, .10, 0, .06, .53],
  sadness:  [.15, -.51, .04, .36, .24, .12, 0, 0, .12, .15],
  irony:    [.12, .08, 0, .05, .11, 0, 0, .77, .87, .04],
  pain:     [.67, -.24, .25, 0, .94, 0, .46, 0, .11, 0],
  joy:      [.13, .84, .09, .31, 0, 0, .12, .15, .12, 0],
  surprise: [0, 0, .57, .96, 0, .64, 0, 0, .10, 0],
};

export function mood(actor, name, strength = 1) {
  const cue = actor.expression || (actor.expression = { mix: new Float32Array(10) });
  cue.pose = poses[name] || poses.neutral;
  cue.amount = Math.max(0, Math.min(1, strength));
  cue.name = name;
}

export function lineMood(text) {
  if (/please|scared|help!|let me go/i.test(text)) return 'fear';
  if (/^ow\b|ouch|hurts/i.test(text)) return 'pain';
  if (/leave me|let go|get off|hate|stop!/i.test(text)) return 'anger';
  if (/great\.|genius|of course|yeah, right|wonderful/i.test(text)) return 'irony';
  if (/sorry|miss you|lonely|sad/i.test(text)) return 'sadness';
  if (/thanks|thank you|hooray|amazing|yes!/i.test(text)) return 'joy';
  if (/\?|wow|what!/i.test(text)) return 'surprise';
  return 'neutral';
}

export function express(x, cue, dt, speaking, accent, closure) {
  const mix = cue.mix;
  const k = 1 - Math.exp(-dt * (cue.name === 'surprise' ? 16 : 8));
  for (let i = 0; i < mix.length; i++) {
    mix[i] += (cue.pose[i] * cue.amount - mix[i]) * k;
    const lip = i !== 0 && i !== 3 && i !== 4 && i !== 8;
    x[i] = Math.min(1, x[i] + mix[i] * (lip && speaking ? .23 : 1));
  }
  x[8] = Math.min(1, x[8] + accent * .38);
  if (speaking) {
    for (const i of [1, 2, 5, 6, 7]) x[i] *= 1 - closure;
    x[9] = Math.max(x[9], closure);
  }
}

// Frame boundaries from Kokoro in milliseconds. Use a short lead-in for lip closure.
export function articulate(env, tokens) {
  if (!tokens) return;
  for (const [start, end, phone] of tokens) {
    const stop = 'mbp'.includes(phone);
    const channel = stop ? env.k : env.o;
    for (let i = Math.max(0, Math.floor(start * .03) - 2); i < Math.min(channel.length, Math.ceil(end * .03) + 2); i++) {
      const ms = i * 1000 / 30;
      const weight = Math.max(0, 1 - Math.max(start - ms - 16, ms - end, 0) / 42);
      channel[i] = Math.max(channel[i], weight * (stop ? 1 : .87));
      if (!stop) env.i[i] *= 1 - weight;
    }
  }
}
