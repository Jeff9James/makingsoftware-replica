(() => {
  const React = __R;
  const { useState, useRef } = React;
  const W = 720, H = 380;
  const A = { x: 280, y: 190, r: 95 };
  const B = { x: 440, y: 230, r: 70 };

  function dist(px, py) {
    const da = Math.hypot(px - A.x, py - A.y) - A.r;
    const db = Math.hypot(px - B.x, py - B.y) - B.r;
    const k = 24;
    const h = Math.max(k - Math.abs(da - db), 0) / k;
    return Math.min(da, db) - h * h * k * 0.25;
  }

  function Widget() {
    const [p, setP] = useState({ x: 600, y: 90 });
    const ref = useRef(null);
    const move = (e) => {
      const r = ref.current.getBoundingClientRect();
      setP({
        x: ((e.clientX - r.left) / r.width) * W,
        y: ((e.clientY - r.top) / r.height) * H
      });
    };
    const d = dist(p.x, p.y);
    const inside = d < 0;
    return React.createElement('div', {
      className: 'sdw',
      style: { border: '1px solid #e3e3e3', borderRadius: '6px', padding: '14px 14px 10px', margin: '28px 0', background: '#fff' }
    },
      React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', textTransform: 'uppercase', letterSpacing: '.04em', color: '#666', margin: '0 0 8px' } },
        'Move the probe. The circle it draws is the distance the field reports.'),
      React.createElement('svg', {
        ref: ref, viewBox: '0 0 ' + W + ' ' + H, width: '100%',
        style: { display: 'block', touchAction: 'none', background: '#fafafa' },
        onPointerMove: move, onPointerDown: move
      },
        React.createElement('circle', { cx: A.x, cy: A.y, r: A.r, fill: '#E8EDFF', stroke: '#000', strokeWidth: 2 }),
        React.createElement('circle', { cx: B.x, cy: B.y, r: B.r, fill: '#E8EDFF', stroke: '#000', strokeWidth: 2 }),
        React.createElement('circle', {
          cx: p.x, cy: p.y, r: Math.max(Math.abs(d), 1),
          fill: 'none', stroke: inside ? '#b00020' : '#0a7d3a', strokeWidth: 1.5, strokeDasharray: '5 5'
        }),
        React.createElement('circle', { cx: p.x, cy: p.y, r: 6, fill: inside ? '#b00020' : '#0a7d3a' })
      ),
      React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', color: '#666', margin: '6px 0 0' } },
        'd = ' + d.toFixed(1) + '  ' + (inside ? 'inside the shape' : 'outside the shape'))
    );
  }
  return React.createElement(Widget, {});
})()
