(() => {
  const React = __R;
  const { useState } = React;
  const N = 18, CELL = 22;

  function hash(i, j, k) {
    let x = Math.sin(i * 127.1 + j * 311.7 + k * 74.7) * 43758.5453;
    return x - Math.floor(x);
  }

  function Widget() {
    const [step, setStep] = useState(35);
    const [seed, setSeed] = useState(1);
    const cells = [];
    const t = step / 100;
    for (let i = 0; i < N; i++) {
      for (let j = 0; j < N; j++) {
        const dx = (j - N / 2 + 0.5) / (N / 2);
        const dy = (i - N / 2 + 0.5) / (N / 2);
        const target = Math.hypot(dx, dy) < 0.72 ? 0.15 : 0.92;
        const noise = hash(i, j, seed);
        const v = noise + (target - noise) * t;
        const g = Math.round(255 * v);
        cells.push(React.createElement('rect', {
          key: i + '-' + j, x: j * CELL, y: i * CELL, width: CELL - 1, height: CELL - 1,
          fill: 'rgb(' + g + ',' + g + ',' + g + ')'
        }));
      }
    }
    return React.createElement('div', {
      className: 'dnw',
      style: { border: '1px solid #e3e3e3', borderRadius: '6px', padding: '14px', margin: '28px 0', background: '#fff', display: 'flex', gap: '18px', flexWrap: 'wrap' }
    },
      React.createElement('style', { dangerouslySetInnerHTML: { __html: '.dnw input[type=range]{-webkit-appearance:none;appearance:none;height:4px;background:#e3e3e3;border-radius:2px;outline:none;width:100%}.dnw input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:14px;height:14px;border-radius:50%;background:#000;cursor:pointer}' } }),
      React.createElement('svg', { viewBox: '0 0 ' + (N * CELL) + ' ' + (N * CELL), width: '300', style: { display: 'block', flex: '0 0 auto' } }, cells),
      React.createElement('div', { style: { flex: '1 1 240px', minWidth: '240px' } },
        React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', textTransform: 'uppercase', letterSpacing: '.04em', color: '#666', margin: '0 0 12px' } },
          'Sampling: noise to structure, one step at a time.'),
        React.createElement('div', { style: { display: 'flex', alignItems: 'center', gap: '10px', fontFamily: 'monospace', fontSize: '12px' } },
          React.createElement('span', { style: { color: '#666' } }, 'step'),
          React.createElement('input', { type: 'range', min: 0, max: 100, value: step, onChange: (e) => setStep(parseInt(e.target.value, 10)) }),
          React.createElement('span', { style: { width: '42px', textAlign: 'right' } }, step + '%')
        ),
        React.createElement('div', { style: { display: 'flex', alignItems: 'center', gap: '10px', marginTop: '12px', fontFamily: 'monospace', fontSize: '12px' } },
          React.createElement('span', { style: { color: '#666' } }, 'seed'),
          React.createElement('input', { type: 'range', min: 1, max: 9, value: seed, onChange: (e) => setSeed(parseInt(e.target.value, 10)) }),
          React.createElement('span', { style: { width: '42px', textAlign: 'right' } }, seed)
        ),
        React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', color: '#666', margin: '12px 0 0' } },
          'A real sampler replaces the interpolation with a network prediction at every step. The seed fixes the starting noise, which is why the same seed reproduces the same image.')
      )
    );
  }
  return React.createElement(Widget, {});
})()
