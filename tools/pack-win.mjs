// Zabalí hru pre Windows do dist/. Do balíka ide len game/ a electron/.
import { packager } from '@electron/packager';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const out = await packager({
  dir: root,
  out: path.join(root, 'dist'),
  name: 'FromZeroToHero',
  platform: 'win32',
  arch: 'x64',
  overwrite: true,
  asar: false,
  prune: true,
  icon: path.join(root, 'electron', 'res', 'icon.ico'),
  ignore: [/^\/(tools|tests|dist|\.git.*)($|\/)/]
});
console.log('Hotovo:', out.join(', '));
