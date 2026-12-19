(() => {
  const React = __R;
  const { useState } = React;
  const N = 25;
  const LEVELS = [['L', 7], ['M', 15], ['Q', 25], ['H', 30]];

  function Widget() {
    const [cover, setCover] = useState(12);
    const side = Math.round(N * Math.sqrt(cover / 100));
    const off = Math.floor((N - side) / 2);
    const cells = [];
    for (let i = 0; i < N; i++) {
      for (let j = 0; j < N; j++) {
        const covered = i >= off && i < off + side && j >= off && j < off + side;
        const dark = ((i * 7 + j * 13 + i * j) % 5) < 2;
        cells.push(React.createElement('rect', {
          key: i + '-' + j, x: j * 12, y: i * 12, width: 12, height: 12,
          fill: covered ? '#e8e8e8' : (dark ? '#000' : '#fff')
        }));
      }
    }
    const bars = LEVELS.map(([name, pct]) => {
      const ok = cover <= pct;
      return React.createElement('div', {
        key: name,
        style: { flex: '1', textAlign: 'center', fontFamily: 'monospace', fontSize: '12px', color: ok ? '#0a7d3a' : '#b00020' }
      },
        React.createElement('div', {
          style: { height: '8px', borderRadius: '4px', marginBottom: '6px', background: ok ? '#A8F0C0' : '#FFD5D5' }
        }),
        name + ' · ' + pct + '%',
        React.createElement('div', { style: { fontSize: '10px', color: '#666' } }, ok ? 'decodes' : 'fails')
      );
    });
    return React.createElement('div', {
      className: 'qrw',
      style: { border: '1px solid #e3e3e3', borderRadius: '6px', padding: '14px 14px 10px', margin: '28px 0', background: '#fff', display: 'flex', gap: '18px', alignItems: 'flex-start', flexWrap: 'wrap' }
    },
      React.createElement('style', { dangerouslySetInnerHTML: { __html: '.qrw input[type=range]{-webkit-appearance:none;appearance:none;height:4px;background:#e3e3e3;border-radius:2px;outline:none;width:100%}.qrw input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:14px;height:14px;border-radius:50%;background:#000;cursor:pointer}' } }),
      React.createElement('svg', { viewBox: '0 0 ' + (N * 12) + ' ' + (N * 12), width: '300', style: { display: 'block', flex: '0 0 auto' } }, cells),
      React.createElement('div', { style: { flex: '1 1 240px', minWidth: '240px' } },
        React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', textTransform: 'uppercase', letterSpacing: '.04em', color: '#666', margin: '0 0 10px' } },
          'Cover the middle of the code and see which error correction level survives.'),
        React.createElement('div', { style: { display: 'flex', alignItems: 'center', gap: '10px', fontFamily: 'monospace', fontSize: '12px' } },
          React.createElement('span', { style: { color: '#666' } }, 'logo'),
          React.createElement('input', {
            type: 'range', min: 0, max: 40, step: 1, value: cover,
            onChange: (e) => setCover(parseInt(e.target.value, 10))
          }),
          React.createElement('span', { style: { width: '42px', textAlign: 'right' } }, cover + '%')
        ),
        React.createElement('div', { style: { display: 'flex', gap: '8px', marginTop: '14px' } }, bars),
        React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', color: '#666', margin: '10px 0 0' } },
          'Real codes correct per block, not per symbol, so an even cover is kinder than a crease.')
      )
    );
  }
  return React.createElement(Widget, {});
})()
