(() => {
  const React = __R;
  const { useState } = React;

  function Widget() {
    const [bits, setBits] = useState([0, 1, 0, 1, 1, 0, 1, 0]);
    const toggle = (i) => setBits(bits.map((b, k) => (k === i ? 1 - b : b)));
    const unsigned = bits.reduce((acc, b, i) => acc + b * Math.pow(2, 7 - i), 0);
    const signed = unsigned > 127 ? unsigned - 256 : unsigned;
    const hex = unsigned.toString(16).toUpperCase().padStart(2, '0');
    const cell = (b, i) => React.createElement('button', {
      key: i,
      onClick: () => toggle(i),
      style: {
        width: '46px', height: '58px', marginRight: '6px', cursor: 'pointer',
        fontFamily: 'monospace', fontSize: '20px', fontWeight: 'bold',
        border: '1px solid ' + (b ? '#000' : '#ccc'),
        background: b ? '#000' : '#fff', color: b ? '#fff' : '#999', borderRadius: '4px'
      }
    }, b);
    const val = (label, value, note) => React.createElement('div', { style: { flex: '1', minWidth: '110px' } },
      React.createElement('div', { style: { fontFamily: 'monospace', fontSize: '10px', textTransform: 'uppercase', letterSpacing: '.06em', color: '#666' } }, label),
      React.createElement('div', { style: { fontFamily: 'monospace', fontSize: '22px' } }, value),
      note ? React.createElement('div', { style: { fontFamily: 'monospace', fontSize: '10px', color: '#999' } }, note) : null
    );
    return React.createElement('div', {
      className: 'bitw',
      style: { border: '1px solid #e3e3e3', borderRadius: '6px', padding: '14px', margin: '28px 0', background: '#fff' }
    },
      React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', textTransform: 'uppercase', letterSpacing: '.04em', color: '#666', margin: '0 0 10px' } },
        'Click the bits. Same byte, three readings.'),
      React.createElement('div', { style: { display: 'flex', flexWrap: 'wrap' } },
        bits.map((b, i) => cell(b, i))
      ),
      React.createElement('div', { style: { display: 'flex', gap: '10px', marginTop: '16px', flexWrap: 'wrap' } },
        val('unsigned', unsigned, '0 to 255'),
        val('signed', signed, 'two\u2019s complement'),
        val('hex', '0x' + hex, 'two hex digits')
      )
    );
  }
  return React.createElement(Widget, {});
})()
