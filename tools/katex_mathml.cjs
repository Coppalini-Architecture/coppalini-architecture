// Reads a JSON array of TeX strings on stdin, writes a JSON array of MathML strings on stdout.
// Usage: NODE_PATH=<dir containing node_modules/katex> node tools/katex_mathml.cjs < in.json > out.json
const katex = require('katex');
let buf = '';
process.stdin.on('data', d => (buf += d));
process.stdin.on('end', () => {
  const tex = JSON.parse(buf);
  const out = tex.map(t => katex.renderToString(t, { output: 'mathml', throwOnError: true, strict: false }));
  process.stdout.write(JSON.stringify(out));
});
