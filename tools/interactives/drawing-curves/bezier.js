(() => {
  const React = __R;
  const { useState } = React;
  const W = 760, H = 400;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const lerp = (a, b, u) => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u];

  function Widget() {
    const [pts, setPts] = useState([[90, 320], [230, 70], [520, 350], [660, 110]]);
    const [t, setT] = useState(0.45);
    const [drag, setDrag] = useState(-1);
    const A = lerp(pts[0], pts[1], t), B = lerp(pts[1], pts[2], t), C = lerp(pts[2], pts[3], t);
    const D = lerp(A, B, t), E = lerp(B, C, t), F = lerp(D, E, t);
    const path = `M${pts[0][0]},${pts[0][1]} C${pts[1][0]},${pts[1][1]} ${pts[2][0]},${pts[2][1]} ${pts[3][0]},${pts[3][1]}`;
    const move = (e) => {
      if (drag < 0) return;
      const r = e.currentTarget.getBoundingClientRect();
      const x = (e.clientX - r.left) * (W / r.width);
      const y = (e.clientY - r.top) * (H / r.height);
      setPts((p) => p.map((q, i) => (i === drag ? [clamp(x, 10, W - 10), clamp(y, 10, H - 10)] : q)));
    };
    const dot = (p, fill, r) => React.createElement('circle', { cx: p[0], cy: p[1], r: r || 8, fill: fill, stroke: '#000', strokeWidth: 1.5 });
    const line = (a, b, dash, stroke, w) => React.createElement('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: stroke || '#000', strokeWidth: w || 1.5, strokeDasharray: dash || null });
    const handle = (i, p) => React.createElement('circle', {
      key: 'h' + i, cx: p[0], cy: p[1], r: 10, fill: '#A0B4FF', stroke: '#000', strokeWidth: 2,
      style: { cursor: 'grab' }, onPointerDown: (e) => { e.preventDefault(); setDrag(i); }
    });
    return React.createElement('div', {
      className: 'dcw',
      style: { border: '1px solid #e3e3e3', borderRadius: '6px', padding: '14px 14px 10px', margin: '28px 0', background: '#fff' }
    },
      React.createElement('style', { dangerouslySetInnerHTML: { __html: '.dcw input[type=range]{-webkit-appearance:none;appearance:none;height:4px;background:#e3e3e3;border-radius:2px;outline:none}.dcw input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:14px;height:14px;border-radius:50%;background:#000;cursor:pointer}' } }),
      React.createElement('p', {
        style: { fontFamily: 'monospace', fontSize: '11px', textTransform: 'uppercase', letterSpacing: '.04em', color: '#666', margin: '0 0 8px' }
      }, 'Drag the two blue control points. Slide t.'),
      React.createElement('svg', {
        viewBox: `0 0 ${W} ${H}`, width: '100%', style: { display: 'block', touchAction: 'none' },
        onPointerMove: move, onPointerUp: () => setDrag(-1), onPointerLeave: () => setDrag(-1)
      },
        line(pts[0], pts[1], '6 6', '#bbb'),
        line(pts[1], pts[2], '6 6', '#bbb'),
        line(pts[2], pts[3], '6 6', '#bbb'),
        React.createElement('path', { d: path, fill: 'none', stroke: '#000', strokeWidth: 3 }),
        line(A, B, null, '#4DD8FF', 2),
        line(B, C, null, '#4DD8FF', 2),
        line(D, E, null, '#E0B0FF', 2),
        dot(A, '#4DD8FF', 6), dot(B, '#4DD8FF', 6), dot(C, '#4DD8FF', 6),
        dot(D, '#E0B0FF', 6), dot(E, '#E0B0FF', 6),
        dot(F, '#FF9A9A', 9),
        dot(pts[0], '#000', 6), dot(pts[3], '#000', 6),
        handle(1, pts[1]), handle(2, pts[2])
      ),
      React.createElement('div', { style: { display: 'flex', alignItems: 'center', gap: '12px', marginTop: '10px', fontFamily: 'monospace', fontSize: '12px' } },
        React.createElement('span', { style: { color: '#666' } }, 't'),
        React.createElement('input', {
          type: 'range', min: 0, max: 1, step: 0.01, value: t,
          onChange: (e) => setT(parseFloat(e.target.value)),
          style: { flex: '1', accentColor: '#000' }
        }),
        React.createElement('span', { style: { width: '46px', textAlign: 'right' } }, t.toFixed(2))
      ),
      React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', color: '#666', margin: '6px 0 0' } },
        'The pink point is the curve point at t. Everything else is a lerp.')
    );
  }
  return React.createElement(Widget, {});
})()
