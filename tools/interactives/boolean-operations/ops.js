(() => {
  const React = __R;
  const { useState } = React;
  const W = 640, H = 340;
  const A = { x: 250, y: 170, r: 115 };
  const B = { x: 400, y: 170, r: 115 };
  const OPS = ['union', 'intersection', 'subtract', 'xor'];

  function inside(c, x, y) {
    return Math.hypot(x - c.x, y - c.y) <= c.r;
  }

  function Widget() {
    const [op, setOp] = useState('union');
    const [bx, setBx] = useState(400);
    const Bx = { x: bx, y: 170, r: 115 };
    const step = 8;
    const cells = [];
    for (let y = 0; y < H; y += step) {
      for (let x = 0; x < W; x += step) {
        const inA = inside(A, x, y), inB = inside(Bx, x, y);
        let on = false;
        if (op === 'union') on = inA || inB;
        else if (op === 'intersection') on = inA && inB;
        else if (op === 'subtract') on = inA && !inB;
        else on = inA !== inB;
        if (on) {
          cells.push(React.createElement('rect', {
            key: x + '-' + y, x: x, y: y, width: step, height: step, fill: '#A0B4FF'
          }));
        }
      }
    }
    return React.createElement('div', {
      className: 'bow',
      style: { border: '1px solid #e3e3e3', borderRadius: '6px', padding: '14px', margin: '28px 0', background: '#fff' }
    },
      React.createElement('div', { style: { display: 'flex', gap: '10px', marginBottom: '10px', flexWrap: 'wrap' } },
        OPS.map((o) => React.createElement('button', {
          key: o,
          onClick: () => setOp(o),
          style: {
            fontFamily: 'monospace', fontSize: '11px', textTransform: 'uppercase', letterSpacing: '.04em',
            padding: '6px 10px', borderRadius: '4px', cursor: 'pointer',
            border: '1px solid ' + (o === op ? '#000' : '#ddd'),
            background: o === op ? '#000' : '#fff', color: o === op ? '#fff' : '#000'
          }
        }, o))
      ),
      React.createElement('svg', { viewBox: '0 0 ' + W + ' ' + H, width: '100%', style: { display: 'block', background: '#fff' } },
        cells,
        React.createElement('circle', { cx: A.x, cy: A.y, r: A.r, fill: 'none', stroke: '#000', strokeWidth: 1.5, strokeDasharray: '4 4' }),
        React.createElement('circle', { cx: Bx.x, cy: Bx.y, r: Bx.r, fill: 'none', stroke: '#000', strokeWidth: 1.5, strokeDasharray: '4 4' }),
        React.createElement('text', { x: A.x - A.r - 10, y: A.y - A.r - 6, fontFamily: 'monospace', fontSize: '12', fill: '#666' }, 'A'),
        React.createElement('text', { x: Bx.x + Bx.r + 6, y: Bx.y - Bx.r - 6, fontFamily: 'monospace', fontSize: '12', fill: '#666' }, 'B')
      ),
      React.createElement('div', { style: { display: 'flex', alignItems: 'center', gap: '10px', marginTop: '10px', fontFamily: 'monospace', fontSize: '12px' } },
        React.createElement('span', { style: { color: '#666' } }, 'move B'),
        React.createElement('input', {
          type: 'range', min: 200, max: 560, value: bx,
          onChange: (e) => setBx(parseInt(e.target.value, 10)),
          style: { flex: '1', accentColor: '#000' }
        })
      ),
      React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', color: '#666', margin: '8px 0 0' } },
        'Every pixel asks two yes/no questions. The operation decides what to do with the answers.')
    );
  }
  return React.createElement(Widget, {});
})()
