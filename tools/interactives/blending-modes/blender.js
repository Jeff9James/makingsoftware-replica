(() => {
  const React = __R;
  const { useState } = React;

  const MODES = {
    normal: (b, s) => s,
    multiply: (b, s) => b * s,
    screen: (b, s) => 1 - (1 - b) * (1 - s),
    overlay: (b, s) => (b < 0.5 ? 2 * b * s : 1 - 2 * (1 - b) * (1 - s)),
    difference: (b, s) => Math.abs(b - s),
    darken: (b, s) => Math.min(b, s),
    lighten: (b, s) => Math.max(b, s)
  };
  const FORMULA = {
    normal: 'result = source',
    multiply: 'result = backdrop * source',
    screen: 'result = 1 - (1 - backdrop)(1 - source)',
    overlay: 'result = backdrop < 0.5 ? 2bs : 1 - 2(1-b)(1-s)',
    difference: 'result = |backdrop - source|',
    darken: 'result = min(backdrop, source)',
    lighten: 'result = max(backdrop, source)'
  };

  const hex = (c) => '#' + c.map((v) => Math.round(v * 255).toString(16).padStart(2, '0')).join('');

  function Widget() {
    const [mode, setMode] = useState('multiply');
    const [b, setB] = useState([0.85, 0.45, 0.35]);
    const [s, setS] = useState([0.25, 0.55, 0.85]);
    const fn = MODES[mode];
    const out = b.map((v, i) => fn(v, s[i]));
    const swatch = (c, label) => React.createElement('div', { style: { flex: '1', textAlign: 'center' } },
      React.createElement('div', { style: { height: '70px', borderRadius: '4px', background: hex(c), border: '1px solid #ddd' } }),
      React.createElement('div', { style: { fontFamily: 'monospace', fontSize: '10px', color: '#666', marginTop: '6px' } }, label)
    );
    return React.createElement('div', {
      className: 'blw',
      style: { border: '1px solid #e3e3e3', borderRadius: '6px', padding: '14px', margin: '28px 0', background: '#fff' }
    },
      React.createElement('div', { style: { display: 'flex', gap: '10px', marginBottom: '12px', flexWrap: 'wrap' } },
        Object.keys(MODES).map((m) => React.createElement('button', {
          key: m,
          onClick: () => setMode(m),
          style: {
            fontFamily: 'monospace', fontSize: '11px', textTransform: 'uppercase', letterSpacing: '.04em',
            padding: '6px 10px', borderRadius: '4px', cursor: 'pointer',
            border: '1px solid ' + (m === mode ? '#000' : '#ddd'),
            background: m === mode ? '#000' : '#fff', color: m === mode ? '#fff' : '#000'
          }
        }, m))
      ),
      React.createElement('div', { style: { display: 'flex', gap: '10px', alignItems: 'center' } },
        swatch(b, 'BACKDROP'),
        React.createElement('div', { style: { fontFamily: 'monospace', fontSize: '16px', color: '#999' } }, '\u2192'),
        swatch(s, 'SOURCE'),
        React.createElement('div', { style: { fontFamily: 'monospace', fontSize: '16px', color: '#999' } }, '='),
        swatch(out, 'RESULT')
      ),
      React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', color: '#666', margin: '12px 0 8px' } }, FORMULA[mode]),
      React.createElement('div', { style: { display: 'flex', gap: '14px', fontFamily: 'monospace', fontSize: '11px', color: '#666', flexWrap: 'wrap' } },
        ['r', 'g', 'b'].map((ch, i) => React.createElement('label', { key: ch, style: { display: 'flex', alignItems: 'center', gap: '6px' } },
          'source ' + ch,
          React.createElement('input', {
            type: 'range', min: 0, max: 100, value: Math.round(s[i] * 100),
            onChange: (e) => { const v = parseInt(e.target.value, 10) / 100; setS(s.map((x, k) => (k === i ? v : x))); },
            style: { width: '90px', accentColor: '#000' }
          })
        ))
      )
    );
  }
  return React.createElement(Widget, {});
})()
