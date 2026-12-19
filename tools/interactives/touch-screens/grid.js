(() => {
  const React = __R;
  const { useState, useRef } = React;
  const COLS = 12, ROWS = 8, CELL = 60, PAD = 20;
  const W = COLS * CELL + PAD * 2, H = ROWS * CELL + PAD * 2;

  function Widget() {
    const [pos, setPos] = useState({ x: 6.2, y: 3.4 });
    const [down, setDown] = useState(false);
    const ref = useRef(null);
    const move = (e) => {
      const r = ref.current.getBoundingClientRect();
      const x = ((e.clientX - r.left) / r.width) * W;
      const y = ((e.clientY - r.top) / r.height) * H;
      setPos({ x: (x - PAD) / CELL, y: (y - PAD) / CELL });
    };
    const cells = [];
    for (let i = 0; i < ROWS; i++) {
      for (let j = 0; j < COLS; j++) {
        const d2 = (j - pos.x) * (j - pos.x) + (i - pos.y) * (i - pos.y);
        const v = Math.exp(-d2 / 1.6);
        const g = Math.round(255 - 190 * v);
        cells.push(React.createElement('rect', {
          key: i + '-' + j, x: PAD + j * CELL, y: PAD + i * CELL, width: CELL - 2, height: CELL - 2,
          fill: 'rgb(255,' + g + ',' + g + ')', stroke: '#eee'
        }));
      }
    }
    const lines = [];
    for (let j = 0; j < COLS; j++) lines.push(React.createElement('line', { key: 'c' + j, x1: PAD + j * CELL + CELL / 2, y1: PAD, x2: PAD + j * CELL + CELL / 2, y2: H - PAD, stroke: '#8FA0E8', strokeWidth: 1.5 }));
    for (let i = 0; i < ROWS; i++) lines.push(React.createElement('line', { key: 'r' + i, x1: PAD, y1: PAD + i * CELL + CELL / 2, x2: W - PAD, y2: PAD + i * CELL + CELL / 2, stroke: '#C08FD8', strokeWidth: 1.5 }));
    return React.createElement('div', {
      className: 'tsw',
      style: { border: '1px solid #e3e3e3', borderRadius: '6px', padding: '14px 14px 10px', margin: '28px 0', background: '#fff' }
    },
      React.createElement('style', { dangerouslySetInnerHTML: { __html: '.tsw svg{cursor:crosshair}' } }),
      React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', textTransform: 'uppercase', letterSpacing: '.04em', color: '#666', margin: '0 0 8px' } },
        'Move the pointer across the grid. Every crossing reads a number.'),
      React.createElement('svg', {
        ref: ref, viewBox: '0 0 ' + W + ' ' + H, width: '100%', style: { display: 'block', touchAction: 'none' },
        onPointerMove: move, onPointerDown: (e) => { setDown(true); move(e); }, onPointerUp: () => setDown(false), onPointerLeave: () => setDown(false)
      },
        cells, lines,
        React.createElement('circle', { cx: PAD + pos.x * CELL + CELL / 2, cy: PAD + pos.y * CELL + CELL / 2, r: 9, fill: '#4DD8FF', stroke: '#000', strokeWidth: 2 })
      ),
      React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', color: '#666', margin: '6px 0 0' } },
        'Centroid: ' + pos.x.toFixed(2) + ', ' + pos.y.toFixed(2) + ' electrodes')
    );
  }
  return React.createElement(Widget, {});
})()
