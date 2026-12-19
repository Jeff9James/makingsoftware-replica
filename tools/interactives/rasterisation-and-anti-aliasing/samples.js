(() => {
  const React = __R;
  const { useState } = React;
  const N = 26, CELL = 16;
  const OPTIONS = [1, 2, 4, 8, 16];

  function Widget() {
    const [k, setK] = useState(4);
    const cells = [];
    const cx = N / 2, cy = N / 2, r = N * 0.36;
    for (let i = 0; i < N; i++) {
      for (let j = 0; j < N; j++) {
        let hits = 0;
        for (let sy = 0; sy < k; sy++) {
          for (let sx = 0; sx < k; sx++) {
            const px = j + (sx + 0.5) / k;
            const py = i + (sy + 0.5) / k;
            if (Math.hypot(px - cx, py - cy) <= r) hits++;
          }
        }
        const cov = hits / (k * k);
        const g = Math.round(255 - 210 * cov);
        cells.push(React.createElement('rect', {
          key: i + '-' + j, x: j * CELL, y: i * CELL, width: CELL, height: CELL,
          fill: 'rgb(' + g + ',' + g + ',' + g + ')'
        }));
      }
    }
    return React.createElement('div', {
      className: 'aaw',
      style: { border: '1px solid #e3e3e3', borderRadius: '6px', padding: '14px', margin: '28px 0', background: '#fff', display: 'flex', gap: '18px', flexWrap: 'wrap', alignItems: 'flex-start' }
    },
      React.createElement('svg', { viewBox: '0 0 ' + (N * CELL) + ' ' + (N * CELL), width: '320', style: { display: 'block', flex: '0 0 auto', shapeRendering: 'crispEdges' } }, cells),
      React.createElement('div', { style: { flex: '1 1 220px', minWidth: '220px' } },
        React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', textTransform: 'uppercase', letterSpacing: '.04em', color: '#666', margin: '0 0 12px' } },
          'Samples per pixel. ' + (k * k) + ' of them.'),
        React.createElement('div', { style: { display: 'flex', gap: '6px', flexWrap: 'wrap' } },
          OPTIONS.map((o) => React.createElement('button', {
            key: o,
            onClick: () => setK(o),
            style: {
              fontFamily: 'monospace', fontSize: '11px', padding: '6px 9px', borderRadius: '4px', cursor: 'pointer',
              border: '1px solid ' + (o === k ? '#000' : '#ddd'),
              background: o === k ? '#000' : '#fff', color: o === k ? '#fff' : '#000'
            }
          }, o + '\u00d7' + o))
        ),
        React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', color: '#666', margin: '14px 0 0' } },
          'One sample is a rasteriser. The rest are the average it was trying to compute.')
      )
    );
  }
  return React.createElement(Widget, {});
})()
