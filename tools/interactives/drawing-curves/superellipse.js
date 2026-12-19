(() => {
  const React = __R;
  const { useState } = React;

  function points(a, b, n) {
    const out = [];
    for (let i = 0; i <= 240; i++) {
      const th = (2 * Math.PI * i) / 240;
      const c = Math.cos(th), s = Math.sin(th);
      const x = a * Math.sign(c) * Math.pow(Math.abs(c), 2 / n);
      const y = b * Math.sign(s) * Math.pow(Math.abs(s), 2 / n);
      out.push(x.toFixed(1) + ',' + y.toFixed(1));
    }
    return out.join(' ');
  }

  function Widget() {
    const [n, setN] = useState(2.5);
    const pts = points(300, 190, n);
    return React.createElement('div', {
      className: 'dcw',
      style: { border: '1px solid #e3e3e3', borderRadius: '6px', padding: '14px 14px 10px', margin: '28px 0', background: '#fff' }
    },
      React.createElement('style', { dangerouslySetInnerHTML: { __html: '.dcw input[type=range]{-webkit-appearance:none;appearance:none;height:4px;background:#e3e3e3;border-radius:2px;outline:none}.dcw input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:14px;height:14px;border-radius:50%;background:#000;cursor:pointer}' } }),
      React.createElement('p', {
        style: { fontFamily: 'monospace', fontSize: '11px', textTransform: 'uppercase', letterSpacing: '.04em', color: '#666', margin: '0 0 8px' }
      }, 'Drag the exponent. n = 2 is an ellipse, n = 10 is nearly a square.'),
      React.createElement('svg', { viewBox: '-340 -230 680 460', width: '100%', style: { display: 'block' } },
        React.createElement('rect', { x: -320, y: -200, width: 640, height: 400, fill: 'none', stroke: '#ddd', strokeDasharray: '6 6' }),
        React.createElement('polygon', { points: pts, fill: '#E8EDFF', stroke: '#000', strokeWidth: 2.5 })
      ),
      React.createElement('div', { style: { display: 'flex', alignItems: 'center', gap: '12px', marginTop: '10px', fontFamily: 'monospace', fontSize: '12px' } },
        React.createElement('span', { style: { color: '#666' } }, 'n'),
        React.createElement('input', {
          type: 'range', min: 0.1, max: 10, step: 0.1, value: n,
          onChange: (e) => setN(parseFloat(e.target.value)),
          style: { flex: '1', accentColor: '#000' }
        }),
        React.createElement('span', { style: { width: '46px', textAlign: 'right' } }, n.toFixed(1))
      )
    );
  }
  return React.createElement(Widget, {});
})()
